"""Source-locating section references are not requested numeric answer objects."""
import re


_SECTION_NUMBER = r'[0-9]+(?:\.[0-9]+){0,3}'
_CITED_SECTION = re.compile(r'(?:§\s*|\bsection\s+)(' + _SECTION_NUMBER + r')(?![\d]|\.\d)', re.I)
_SECTION_HEADING = re.compile(r'^\s*(' + _SECTION_NUMBER + r')(?=\s+\S)')
_CITED_PAGE = re.compile(r'第\s*([1-9][0-9]*)\s*页|\b(?:page|p\.)\s*([1-9][0-9]*)(?![\d]|[.,]\d)', re.I)
_PINNED_ARXIV = re.compile(r'arxiv:[0-9]{4}\.[0-9]{4,5}v[1-9][0-9]*', re.I)


def split_cited_locators(text, support):
    """Validate explicit locators against the claim's cited revision and locations."""
    identities = {(item.get('sourceVersionId'), item.get('contentHash')) for item in support}
    if len(identities) != 1 or any(item.get('accessLevel') != 'fulltext' for item in support):
        return text, []
    revision, digest = next(iter(identities))
    if not digest or not _PINNED_ARXIV.fullmatch(revision or ''):
        return text, []

    locations = [item.get('location') or {} for item in support]
    pages = {str(location['page']) for location in locations
             if type(location.get('page')) is int and location['page'] > 0}
    sections = {match[1] for location in locations
                for heading in (location.get('section') or '').split(' / ')
                if (match := _SECTION_HEADING.match(heading))}
    unsupported = []

    def remove_locator(match, known):
        value = next(value for value in match.groups() if value is not None)
        if value not in known:
            unsupported.append(match[0])
        return ' '

    text = _CITED_SECTION.sub(lambda match: remove_locator(match, sections), text)
    text = _CITED_PAGE.sub(lambda match: remove_locator(match, pages), text)
    return text, unsupported


def without_section_locators(text):
    # A direct request for the section identity keeps the existing exact check.
    if re.search(r'章节号|章号|节号|第几[章节]|编号|\b(?:section|chapter)\s+(?:number|identifier)|\bwhich\s+(?:section|chapter)\b',text,re.I):
        return text
    number=r'\d+(?:\.\d+){0,3}'
    text=re.sub(r'第\s*'+number+r'\s*[节章](?=中|里|内|的|所)', '',text)
    text=re.sub(r'\b(?:in|within|from|under)\s+(?:section|chapter)\s+'+number+r'(?![\d.])\b','',text,flags=re.I)
    return re.sub(r'\b(?:section|chapter)\s+'+number+r"(?![\d.])(?:'s|’s)\s*",'',text,flags=re.I)


def changes_pinned_locators(original, edited, evidence):
    """Keep known source coordinates through a prose-only edit."""
    support = [row for row in evidence if row.get('evidenceId') in original.get('evidenceRefs', ())]
    text = original['text']
    stripped, unknown = split_cited_locators(text, support)
    if unknown or text == stripped:
        return False

    def coordinates(value):
        return ({match.group().lower() for match in _PINNED_ARXIV.finditer(value)},
                {match[1] for match in _CITED_SECTION.finditer(value)},
                {match[1] or match[2] for match in _CITED_PAGE.finditer(value)})

    return coordinates(text) != coordinates(edited['text'])
