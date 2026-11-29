"""Recover strictly framed metric tables when only original PDF text is available."""

from collections import defaultdict
from itertools import takewhile
import re
import unicodedata

from core.pdf_table_columns import _physical_table_caption, compact, drawing_runs, verify_table_columns


_METRICS = re.compile(r'(?:FPS|Size|Mem|Train|PSNR|SSIM|LPIPS)\s*[↑↓]', re.I)
_CAPTION = re.compile(r'^Table\s*(\d+)\s*[:.]', re.I)
_METRIC_NAME = re.compile(r'FPS|Size|Mem|Train|PSNR|SSIM|LPIPS', re.I)
_METRIC_LABEL = re.compile(r'(FPS|Size|Mem|Train|PSNR|SSIM|LPIPS)\s*[↑↓]?', re.I)
_METHOD_HEADER = re.compile(r'^Method\s*\|\s*Metric\s*', re.I)
_MEASUREMENT = re.compile(r'(?:\d+(?:\.\d+)?(?:[KMG]B)?|\d+h(?:\d+m)?(?:\d+s)?|\d+m(?:\d+s)?|\d+s|[-–—])', re.I)


def _preceding_captions(lines):
    """Find compact grouped headers under a nearby caption, without guessing their cells."""
    for index, line in enumerate(lines):
        header = unicodedata.normalize('NFKC', line)
        prefix = _METHOD_HEADER.match(header)
        if not prefix:
            continue
        content = header[prefix.end():]
        metrics = tuple(match.group(1).casefold() for match in _METRIC_LABEL.finditer(content))
        if (not 4 <= len(metrics) <= 24 or len(set(metrics)) * 2 > len(metrics)
                or _METRIC_LABEL.sub('', content).strip()):
            continue
        captions = [(match[1], label) for label in lines[max(0, index - 5):index]
                    if (match := _CAPTION.match(label))]
        if len(captions) != 1:
            continue

        def data_row(row):
            tokens = re.sub('[†‡]+', ' ', row).split()
            return len(tokens) > len(metrics) and all(_MEASUREMENT.fullmatch(t) for t in tokens[-len(metrics):])

        rows = list(takewhile(data_row, lines[index + 1:index + 35]))
        if 2 <= len(rows) < 34:
            number, label = captions[0]
            yield number, label, metrics, (), lines[index - 1:index + 1], rows


def verified_metric_tables(page, text, *, include_preceding_captions=False):
    """Use text for candidate rows, and PDF coordinates to establish columns."""
    if page.get('/Rotate', 0) % 360:
        return []
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    candidates = []
    for index, header in enumerate(lines):
        marked = _METRICS.findall(header)
        metrics = tuple(name.rstrip('↑↓ ').casefold() for name in marked)
        if (not 4 <= len(metrics) <= 24 or len(set(metrics)) * 2 > len(metrics)
                or _METRICS.sub('', header).strip()):
            continue
        for tail in range(index + 3, min(index + 34, len(lines))):
            caption = _CAPTION.match(lines[tail])
            if caption:
                candidates.append((caption[1], lines[tail], metrics, tuple(name[-1] for name in marked),
                                   lines[max(0, index - 2):index + 1], lines[index + 1:tail]))
                break
    preceding = list(_preceding_captions(lines)) if include_preceding_captions else []
    if not (candidates or preceding) or len(candidates) + len(preceding) > 4:
        return []

    from core.pdf_benchmark_columns import _line_groups, _tokens
    from core.pdf_model_table import horizontal_rules

    runs = drawing_runs(page)
    rules = [(left, right, y) for left, right, y in horizontal_rules(page) if right - left > 60]
    captions = defaultdict(list)
    for run in runs:
        match = _CAPTION.match(run['text'].strip())
        if match:
            captions[match[1]].append(run['y'])
    headers = defaultdict(list)
    physical_lines = _line_groups(runs)
    for line in physical_lines:
        physical_tokens = (unicodedata.normalize('NFKC', token['text'])
                           if include_preceding_captions else token['text']
                           for run in sorted(line, key=lambda item: item['x']) for token in run.get('tokens') or ())
        names = tuple(token.casefold() for token in physical_tokens if _METRIC_NAME.fullmatch(token))
        if names:
            headers[names].append(line[0]['y'])

    tables = []
    for number, caption_line, metrics, directions, heading, plain_rows in [*candidates, *preceding]:
        if len(captions[number]) != 1 or len(headers[metrics]) != 1:
            continue
        header_y, = headers[metrics]
        caption_y, = captions[number]
        if not directions:
            if not 20 <= header_y - caption_y <= 55:
                continue
            separators = [rule for rule in rules if 0 < rule[2] - header_y <= 6]
            if len(separators) != 1:
                continue
            left, right, separator = separators[0]
            tail = compact(plain_rows[-1])
            last = [line[0]['y'] for line in physical_lines
                    if separator < line[0]['y'] <= separator + 18 * len(plain_rows)
                    and compact(''.join(t['text'] for t in _tokens(line))) == tail
                    and all(left - 2 <= run['x'] <= right + 2 for run in line)]
            if len(last) != 1:
                continue
            top, bottom = header_y - 16, last[0] + 1
        else:
            if caption_y <= header_y:
                continue
            stops = [rule for rule in rules if header_y < rule[2] < caption_y and caption_y - rule[2] <= 24]
            if not stops:
                continue
            left, right, bottom = max(stops, key=lambda rule: rule[2])
            starts = [y for x1, x2, y in rules if abs(x1 - left) <= 2 and abs(x2 - right) <= 2
                      and 5 <= header_y - y <= 36]
            if not starts:
                continue
            top = min(starts)
        section = {'tableBounds': [left, top, right - left, bottom - top],
                   'tableRows': [[{'text': value, 'rows': 1, 'cols': 1}]
                                 for value in (' '.join(heading), *plain_rows)]}
        packet = verify_table_columns(section, runs, mixed=True)
        caption = _physical_table_caption(section, runs, row_groups=True)
        if packet and not caption and directions:
            # Centered tables can be narrower than their caption. Accept a
            # unique physically drawn first line only if it crosses the table
            # and exactly matches the extracted caption at its bound baseline.
            baseline = [line for line in physical_lines if abs(line[0]['y'] - caption_y) <= 1.5]
            tokens = _tokens(baseline[0]) if len(baseline) == 1 else []
            printed = ' '.join(token['text'] for token in tokens)
            if (any(left <= token['x'] <= right for token in tokens)
                    and compact(printed) == compact(caption_line)):
                caption = {'number': number, 'text': printed}
        if (not packet or len(packet['rows']) < 2 or not caption or caption['number'] != number
                or not compact(caption['text']).startswith(compact(caption_line))):
            continue
        rows = []
        for n, label, values in packet['rows']:
            source_row = plain_rows[n - 2]
            if not directions and (re.search('[†‡]', source_row) or source_row.split()[-len(metrics):] != values):
                # Require matching literal cell boundaries too. Never move a
                # detached superscript to a neighboring numeric cell.
                continue
            original_label = re.match(r'\s*'.join(map(re.escape, compact(label))).replace(r'\*', r'[*∗]'),
                                      source_row)
            rows.append([n, original_label[0].strip() if original_label else label, values])
        if len(rows) < 2:
            continue
        packet['rows'] = rows
        table = {'number': number, 'caption': caption_line, 'tableData': packet}
        if directions and tuple(metric.casefold() for _, group in packet['groups'] for metric in group) == metrics:
            table['metricDirections'] = directions
        tables.append(table)
    return tables
