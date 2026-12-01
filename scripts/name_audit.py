"""Offline naming-pattern warnings, not a measure of originality or legal clearance."""
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher


def tokens(value):
    value = unicodedata.normalize('NFKC', value)
    value = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', value)
    return re.findall(r'[^\W_]+', value.casefold(), flags=re.UNICODE)


def compact(value):
    return ''.join(tokens(value))


def audit(name, rejected=(), category_words=()):
    if not isinstance(name, str) or not compact(name):
        raise ValueError('Name must contain letters or numbers')
    if not isinstance(rejected, (list, tuple)) or not isinstance(category_words, (list, tuple)):
        raise ValueError('Rejected names and category words must be arrays')
    if any(not isinstance(x, str) or not compact(x) for x in (*rejected, *category_words)):
        raise ValueError('Invalid comparison term')
    parts = tokens(name)
    flat = compact(name)
    warnings = []
    for old in rejected:
        previous = compact(old)
        if flat == previous or (min(len(flat), len(previous)) >= 5 and SequenceMatcher(None, flat, previous, autojunk=False).ratio() >= .82):
            warnings.append({'code': 'REJECTED_SIMILARITY', 'detail': old})
    # Small illustrative English pattern set, intentionally not a universal ban list.
    if flat in {'countmein', 'seeyouthere', 'comealong', 'letsgoout', 'whatstheplan', 'gotanyplans', 'joinus', 'letsgettogether'}:
        warnings.append({'code': 'COMMON_EXPRESSION', 'detail': 'May function as generic invitation or copy rather than a brand.'})
    if len(parts) >= 4:
        warnings.append({'code': 'LONG_PHRASE', 'detail': 'Check spoken recall and brand-reference use.'})
    if len(parts) >= 2 and set(parts) <= {'book','my','get','go','the','a','your','now','with','no','make', *[p for term in category_words for p in tokens(term)]}:
        warnings.append({'code': 'LITERAL_TEMPLATE', 'detail': 'Every token is a category or template word; assess distinctiveness.'})
    return {'name': name, 'warnings': warnings, 'legal_status': 'NOT_CLEARED', 'quality_validated': False}


def main(argv):
    if len(argv) != 2:
        raise ValueError('Usage: python3 scripts/name_audit.py audit-input.json')
    with open(argv[1], encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get('names'), list):
        raise ValueError('Expected an object with a names array')
    print(json.dumps([audit(n, data.get('rejected', []), data.get('category_words', [])) for n in data['names']], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main(sys.argv)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
