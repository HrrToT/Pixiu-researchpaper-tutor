"""Keep exact local passages for requested comparison context."""
from hashlib import sha256
import re

from services.deep_research.quote_context import _sentence_cuts


MARKER = 'comparisonContextPassagesVersion'
LOCATION = 'comparisonContextRole'
METHOD = 'training_and_inference'
RETAINED_INFERENCE = 'retained_inference'
TIMING = 'latency_timing_boundary'
PLATFORM = 'latency_measurement_platform'
_TRAINING = re.compile(r'\b(?:training|gradients?|supervision)\b|训练|梯度', re.I)
_TRAIN_OPERATION = re.compile(r'\bduring training\b|\b(?:generat\w*|suppl\w*)\s+(?:reliable\s+)?gradients?\s+to\b|训练时', re.I)
_INFERENCE = re.compile(r'\b(?:inference|deployment)\b|推理|部署', re.I)
_DIRECT_RETENTION = re.compile(r'\b(?:only\s+(?:uses?|keeps?|retains?)|discard\w*|remov\w*)\b|仅(?:保留|使用)|移除', re.I)
_RETAINED = re.compile(r'\b(?:used for inference|retains?)\b|保留', re.I)
_LATENCY = re.compile(r'\blatenc\w*|延迟|计时', re.I)
_TIMING = re.compile(r'\b(?:timing|boundar\w*|protocol\w*|hardware|post.processing)\b|边界|口径|硬件|计时', re.I)
_IO_EXCLUSION = re.compile(
    r'\bI/O\s*(?:overhead\s+)?(?:is\s+)?(?:omitted|excluded)\b|'
    r'\b(?:omit|exclude)\w*\s+(?:the\s+)?I/O\b', re.I)
_POSTPROCESS = re.compile(r'\bpost.processing\b|\bNMS\b', re.I)
_MEASURED = re.compile(r'\b(?:measur\w*|test\w*|evaluat\w*)\b|测量|测试', re.I)
_DEVICE = re.compile(r'\b(?:GPU|CPU)\b|显卡|处理器', re.I)
_INFERENCE_RUNTIME = re.compile(r'\b(?:TensorRT|ONNX Runtime|FP16|FP32|INT8)\b', re.I)


def enabled(record):
    return type(record.get(MARKER)) is int and record[MARKER] == 1


def requested_roles(query):
    roles = []
    if _TRAINING.search(query) and _INFERENCE.search(query):
        roles.append(METHOD)
    if _LATENCY.search(query) and _TIMING.search(query):
        roles.extend((TIMING, PLATFORM))
    return roles


def _matches(text, role):
    text = ' '.join(text.split())
    if role == METHOD:
        return _TRAINING.search(text) and _INFERENCE.search(text) and (
            _DIRECT_RETENTION.search(text) or _RETAINED.search(text))
    if role == RETAINED_INFERENCE:
        return _INFERENCE.search(text) and _DIRECT_RETENTION.search(text)
    if role == PLATFORM:
        return _LATENCY.search(text) and _MEASURED.search(text) and _DEVICE.search(text) and _INFERENCE_RUNTIME.search(text)
    return _IO_EXCLUSION.search(text) and _POSTPROCESS.search(text) and _LATENCY.search(text)


def _literal_candidate(pages, role):
    best = None
    for page in pages:
        text = page.get('text', '')
        if not _matches(text, role):
            continue
        cuts = sorted({0, *_sentence_cuts(text), len(text)})
        for right in range(1, len(cuts)):
            for left in range(max(0, right - 4), right):
                offset = cuts[left]
                raw = text[offset:cuts[right]]
                quote = raw.strip()
                if not 80 <= len(quote.encode('utf8')) <= 780 or not _matches(quote, role):
                    continue
                text_window = ' '.join(quote.split())
                if role == METHOD:
                    priority = (not _TRAIN_OPERATION.search(text_window), not _DIRECT_RETENTION.search(text_window))
                elif role == TIMING:
                    priority = (not re.search(r'\b(?:val|validation)\s*set\b', text_window, re.I),
                                not re.search(r'\baverage\s+latency\b', text_window, re.I))
                else:
                    priority = ()
                key = priority, len(quote), page['page'], offset
                if best is None or key < best[0]:
                    best = key, quote, offset + len(raw) - len(raw.lstrip())
    return best


def reserve(rows, candidates, limit, *, already_read=()):
    """Use existing slots, protecting verified tables and occupied context slots."""
    result = list(rows)
    retained = {row['sourceId'] for row in result}
    for candidate in candidates:
        identity = candidate['sourceId']
        if identity in retained or (identity, candidate.get('contentHash')) in already_read:
            continue
        if len(result) >= limit:
            index = next((i for i in range(len(result) - 1, -1, -1)
                          if not result[i].get('tableData') and not result[i].get('location', {}).get(LOCATION)), None)
            if index is None:
                break
            retained.remove(result.pop(index)['sourceId'])
        result.insert(0, candidate)
        retained.add(identity)
    return result


def include(rows, pages, material, query, limit):
    candidates = []
    matches = [(role, _literal_candidate(pages, role)) for role in requested_roles(query)]
    for role, match in tuple(matches):
        if role == METHOD and match and not _matches(match[1], RETAINED_INFERENCE):
            same_page = [page for page in pages if page['page'] == match[0][2]]
            matches.append((RETAINED_INFERENCE, _literal_candidate(same_page, RETAINED_INFERENCE)))
    for role, match in matches:
        if not match:
            continue
        (_, _, page, _), quote, offset = match
        owner = material['materialId']
        content_hash = material['contentHash']
        key = f'{owner}:{content_hash}:{page}:{offset}:{role}'
        candidates.append({'sourceId': 'src_' + sha256(key.encode()).hexdigest(),
                           'pdfId': owner, 'text': quote, 'accessLevel': 'fulltext',
                           'versionId': material.get('versionId') or content_hash, 'contentHash': content_hash,
                           'title': material.get('title', owner), 'retrievalMode': 'pdf_comparison_context',
                           'location': {'page': page, 'offset': offset, LOCATION: role}})
    return reserve(rows, candidates, limit)


def owned_literal(source, location, body, materials):
    role = location.get(LOCATION)
    if (role not in (METHOD, RETAINED_INFERENCE, TIMING, PLATFORM) or source.get('accessLevel') != 'fulltext'
            or source.get('tableData') or body != source.get('text')
            or not 80 <= len(body.encode('utf8')) <= 780 or not _matches(body, role)):
        return False
    return any(source.get('ownerMaterialId') == source.get('workId') == m['materialId']
               and source.get('contentHash') == m['contentHash']
               and source.get('versionId') == (m.get('versionId') or m['contentHash']) for m in materials)
