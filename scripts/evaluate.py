"""Deterministic editorial scoring. Never authenticates evidence or clears trademarks."""
import json
import sys
from datetime import date
from urllib.parse import urlparse

WEIGHTS = dict(fit=25, distinction=20, recall=15, usability=15, emotion=10, extensibility=10, visual=5)
STATUSES = {'NOT_CHECKED', 'INCONCLUSIVE', 'CONFLICT_FOUND', 'NO_MATCH_FOUND'}

def evaluate(candidate):
    if not isinstance(candidate, dict) or not isinstance(candidate.get('name'), str) or not candidate['name'].strip():
        raise ValueError('Candidate needs a name')
    ratings = candidate.get('ratings', {})
    if not isinstance(ratings, dict) or set(ratings) - set(WEIGHTS):
        raise ValueError('Invalid rating dimensions')
    for value in ratings.values():
        if value is not None and (type(value) is not int or not 0 <= value <= 4):
            raise ValueError('Ratings must be integers 0–4 or null')
    hard = candidate.get('hard_failures', [])
    evidence = candidate.get('evidence', [])
    if not isinstance(hard, list) or any(not isinstance(x, str) or not x.strip() for x in hard):
        raise ValueError('Invalid hard failures')
    if not isinstance(evidence, list):
        raise ValueError('Invalid evidence')
    for item in evidence:
        if not isinstance(item, dict) or item.get('status') not in STATUSES:
            raise ValueError('Invalid evidence status')
        if item['status'] != 'NOT_CHECKED':
            for key in ('type','query','market','source','date','observation','limitations'):
                if not isinstance(item.get(key), str) or not item[key].strip():
                    raise ValueError('Missing evidence field: '+key)
            url = urlparse(item['source'])
            if url.scheme not in ('http','https') or not url.netloc:
                raise ValueError('Invalid evidence URL')
            date.fromisoformat(item['date'])
    complete = all(ratings.get(k) is not None for k in WEIGHTS)
    score = sum(WEIGHTS[k]*ratings[k]/4 for k in WEIGHTS) if complete else None
    conflict = any(e['status']=='CONFLICT_FOUND' for e in evidence)
    decision = 'EXCLUDE' if hard or conflict else 'REVIEW' if score is None or score < 65 else 'CREATIVE_SHORTLIST'
    return dict(name=candidate['name'], score=score, decision=decision, legal_status='NOT_CLEARED', evidence_authenticated=False)

if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8') as f:
            data=json.load(f)
        if not isinstance(data,list):
            raise ValueError('Expected candidate array')
        print(json.dumps([evaluate(c) for c in data], ensure_ascii=False, indent=2))
    except (ValueError,OSError,IndexError) as e:
        sys.exit(str(e))
