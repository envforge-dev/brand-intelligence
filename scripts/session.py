"""Local, explicit feedback records; no network or implicit persistence."""
import json
import sys
import unicodedata
from difflib import SequenceMatcher

def key(name):
    return ''.join(c for c in unicodedata.normalize('NFKC', name).casefold() if c.isalnum())

def review(session, candidates):
    if not isinstance(session, dict) or not isinstance(candidates, list):
        raise ValueError('Expected session object and candidate array')
    feedback = session.get('feedback', [])
    if not isinstance(feedback, list):
        raise ValueError('Invalid feedback')
    rejected = []
    for item in feedback:
        if not isinstance(item, dict) or item.get('decision') not in ('like', 'dislike', 'unsure'):
            raise ValueError('Invalid feedback decision')
        name = item.get('name')
        if not isinstance(name, str) or not key(name):
            raise ValueError('Invalid feedback name')
        if item['decision'] == 'dislike':
            rejected.append(name)
    result = []
    for name in candidates:
        if not isinstance(name, str) or not key(name):
            raise ValueError('Invalid candidate')
        x = key(name)
        matches = []
        for old in rejected:
            y = key(old)
            if x == y or (min(len(x), len(y)) >= 4 and SequenceMatcher(None, x, y, autojunk=False).ratio() >= .8):
                matches.append(old)
        result.append({'name': name, 'rejected_similarity': matches})
    return result

if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8') as f:
            session = json.load(f)
        with open(sys.argv[2], encoding='utf-8') as f:
            candidates = json.load(f)
        print(json.dumps(review(session, candidates), ensure_ascii=False, indent=2))
    except (IndexError, OSError, ValueError) as exc:
        sys.exit(str(exc))
