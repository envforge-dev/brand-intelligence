"""Offline duplicate and near-duplicate hints; not trademark screening."""
import json
import sys
import unicodedata
from difflib import SequenceMatcher

def normalize(name):
    return ''.join(c for c in unicodedata.normalize('NFKC', name).casefold() if c.isalnum())

def lint(names):
    if not isinstance(names, list) or any(not isinstance(n, str) or not normalize(n) for n in names):
        raise ValueError('Expected a JSON array of nonempty names')
    flags = []
    for i, a in enumerate(names):
        for b in names[:i]:
            x, y = normalize(a), normalize(b)
            if x == y:
                flags.append({'a': a, 'b': b, 'kind': 'duplicate'})
            elif min(len(x), len(y)) >= 4 and SequenceMatcher(None, x, y, autojunk=False).ratio() >= .8:
                flags.append({'a': a, 'b': b, 'kind': 'similar-spelling'})
    return flags

if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(json.dumps({'flags': lint(json.load(f)), 'legal_status': 'NOT_CHECKED'}, ensure_ascii=False, indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(str(e))
