"""Verify printed classification accuracy and device latency against PDF columns."""
import re
from collections import Counter

from core.pdf_benchmark_columns import _compact, _line_groups, _tokens
from core.pdf_model_table import horizontal_rules
from core.pdf_table_columns import drawing_runs


_LAYOUTS = {
    "NetworkTop1ParamsMAddsCPU": (
        ("Network", "Top1", "Params", "MAdds", "CPU"),
        ("Top-1 (%)", "Params", "MAdds", "CPU latency (ms)"),
        (r"\d+(?:\.\d+)?", r"\d+(?:\.\d+)?[MK]", r"\d+(?:\.\d+)?[MK]", r"\d+(?:\.\d+)?ms|-"),
        ("ImageNet", "milliseconds", "singlelargecore"),
    ),
    "NetworkTop-1MAddsParamsP-1P-2P-3": (
        ("Network", "Top-1", "MAdds", "Params", "P-1", "P-2", "P-3"),
        ("Top-1 (%)", "MAdds", "Params", "Pixel 1 latency (ms)", "Pixel 2 latency (ms)", "Pixel 3 latency (ms)"),
        (r"\d+(?:\.\d+)?", r"\d+(?:\.\d+)?", r"\d+(?:\.\d+)?[MK]",
         r"\d+(?:\.\d+)?", r"\d+(?:\.\d+)?", r"\d+(?:\.\d+)?"),
        ("ImageNet", "Alllatenciesareinms", "singlelargecore"),
    ),
}
_CAPTION = re.compile(r"^Table\s+([1-9]\d*)[.:]\s")


def _header_coordinates(tokens, fields):
    positions = []
    remaining = iter(tokens)
    for field in fields:
        label = ""
        for cell in remaining:
            if not label:
                positions.append(cell["x"])
            label += cell["text"]
            if label == field:
                break
            if not field.startswith(label):
                return None
        else:
            return None
    return positions


def _confirmed_rows(raw, drawings, centers, formats):
    gap = centers[2] - centers[1]
    edges = [centers[1] - gap * .45, *((left + right) / 2 for left, right in zip(centers[1:], centers[2:])),
             centers[-1] + (centers[-1] - centers[-2]) / 2]
    confirmed = []
    previous = -1
    for row_index, text in enumerate(raw, 2):
        matches = [(index, tokens) for index, tokens in enumerate(drawings)
                   if _compact(" ".join(t["text"] for t in tokens)) == _compact(text)]
        if len(matches) != 1 or matches[0][0] <= previous:
            return None
        previous, tokens = matches[0]
        if len(tokens) <= len(formats):
            return None
        prefix, fields = tokens[:-len(formats)], tokens[-len(formats):]
        label = " ".join(cell["text"] for cell in prefix)
        values = [_compact(cell["text"]) for cell in fields]
        if (not all(re.fullmatch(form, value) for form, value in zip(formats, values, strict=True))
                or not all(low <= cell["x"] < high for cell, low, high in zip(fields, edges[:-1], edges[1:], strict=True))):
            return None
        confirmed.append([row_index, label, [value.removesuffix("ms") for value in values]])
    return confirmed if len({r[1] for r in confirmed}) == len(confirmed) else None


def verified_classification_tables(page, text):
    if page.get("/Rotate", 0) % 360 or not any(key in _compact(text) for key in _LAYOUTS):
        return []
    plain = [line.strip() for line in text.splitlines() if line.strip()]
    drawings = [(group[0]["y"], _tokens(group)) for group in _line_groups(drawing_runs(page))]
    rules = horizontal_rules(page)
    accepted = []
    for start, signature in enumerate(map(_compact, plain)):
        if signature not in _LAYOUTS:
            continue
        fields, labels, formats, required_caption = _LAYOUTS[signature]
        end = next((i for i in range(start + 1, min(len(plain), start + 25)) if _CAPTION.match(plain[i])), None)
        if end is None or end < start + 3:
            continue
        for header_y, tokens in drawings:
            for left, right, rule_y in rules:
                if not 0 < rule_y - header_y < 105:
                    continue
                header = [token for token in tokens if left <= token["x"] <= right]
                if _compact(" ".join(token["text"] for token in header)) != signature:
                    continue
                centers = _header_coordinates(header, fields)
                if centers is None:
                    continue
                caption_rows = [
                    y for y, line in drawings if rule_y < y <= header_y + 180
                    and _compact(" ".join(token["text"] for token in line if left - 7 <= token["x"] <= right + 7))
                    == _compact(plain[end])
                ]
                if len(caption_rows) != 1:
                    continue
                caption_y, = caption_rows
                drawing_caption = [
                    _compact(" ".join(token["text"] for token in line if left - 7 <= token["x"] <= right + 7))
                    for y, line in drawings if caption_y <= y <= caption_y + 72
                ]
                drawing_caption = [line for line in drawing_caption if line]
                caption_lines = []
                for line, drawn in zip(plain[end:end + 6], drawing_caption):
                    if _compact(line) != drawn:
                        break
                    caption_lines.append(line)
                caption = " ".join(caption_lines)
                if not all(term in _compact(caption) for term in required_caption):
                    continue
                raw_rows = [[token for token in line if left <= token["x"] <= right]
                            for y, line in drawings if header_y < y < caption_y]
                rows = _confirmed_rows(plain[start + 1:end], raw_rows, centers, formats)
                if rows:
                    table = {"number": _CAPTION.match(plain[end])[1], "caption": caption,
                             "classificationProjection": True,
                             "tableData": {"groups": [["ImageNet", list(labels)]], "rows": rows}}
                    if table not in accepted:
                        accepted.append(table)
    count = Counter(t["number"] for t in accepted)
    return [table for table in accepted if count[table["number"]] == 1]
