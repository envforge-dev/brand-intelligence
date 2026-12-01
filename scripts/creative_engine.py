"""Local English concept discovery and bounded adaptive naming orchestration."""
import argparse
import json
import re
from itertools import combinations
from difflib import SequenceMatcher

# Original editorial concept map. Associations, not dictionary or etymology claims.
BANK = {
    'gathering': ('people friend social group community event together meetup dinner host', 'table porch courtyard common assembly guest bench supper threshold'),
    'movement': ('travel trip walk explore journey outdoors city transport', 'route passage turn trail compass crossing lane waypoint detour'),
    'time': ('weekend evening day schedule book booking time plan appointment', 'interval window hour pause chapter interlude calendar opening'),
    'trust': ('trust safety verified secure reliable privacy confidence', 'anchor seal witness ledger warrant foundation promise harbor'),
    'craft': ('build design create craft product software developer tool', 'workbench seam loom frame joint grain workshop pattern'),
    'learning': ('learn learning education course school training knowledge study', 'margin chapter notebook practice lens question field apprenticeship'),
    'trade': ('shop retail marketplace sell purchase payment business commerce', 'counter exchange basket stall shelf receipt till market'),
    'food': ('food restaurant cafe bakery meal coffee kitchen', 'hearth crumb harvest kettle pantry oven table bloom'),
    'care': ('care wellness health fitness support help wellbeing', 'rest balance rhythm shelter breath tending renewal'),
    'finance': ('finance accounting money budget savings invoice', 'balance measure ledger reserve margin tally yield'),
    'discovery': ('discover new search find experience discovery opportunity', 'glimpse aperture horizon reveal unfolding trail opening'),
    'space': ('home property office space place venue room', 'doorway corner roof alcove landing room threshold'),
}


def words(text):
    return re.findall(r"[a-z]+", text.casefold())


def discover(brief):
    if not isinstance(brief, dict) or not isinstance(brief.get('idea'), str) or not brief['idea'].strip():
        raise ValueError('Brief needs a nonempty idea')
    extra = brief.get('concepts', [])
    if not isinstance(extra, list) or len(extra) > 30 or any(not isinstance(x, str) for x in extra):
        raise ValueError('concepts must be a list of up to 30 strings')
    terms = set(words(brief['idea'] + ' ' + ' '.join(extra)))
    def stem(term):
        return term[:-1] if len(term) > 3 and term.endswith('s') else term
    terms = {stem(t) for t in terms}
    results = []
    for field, (signals, vocabulary) in BANK.items():
        hits = sorted(terms & {stem(t) for t in signals.split()})
        if hits:
            results.append({'field': field, 'matched': hits, 'words': vocabulary.split()})
    return sorted(results, key=lambda x: (-len(x['matched']), x['field']))[:4]


def sound_profile(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError('Name required')
    if not re.fullmatch(r"[A-Za-z '\-]+", name):
        return {'status': 'UNSUPPORTED_SCRIPT_OR_FORM', 'syllables': None}
    parts = words(name)
    if not parts:
        raise ValueError('Name needs letters')
    groups = []
    for part in parts:
        n = len(re.findall(r'[aeiouy]+', part))
        if len(part) > 2 and part.endswith('e') and not part.endswith('le'):
            n -= 1
        groups.append(max(1, n))
    return {'status': 'ENGLISH_ORTHOGRAPHIC_ESTIMATE', 'syllables': sum(groups),
            'word_estimates': groups, 'long_consonant_cluster': any(re.search(r'[bcdfghjklmnpqrstvwxz]{4,}', p) for p in parts)}


def seeds(brief):
    fields = discover(brief)
    pairs = []
    for a, b in combinations(fields, 2):
        for i in range(3):
            left, right = a['words'][i], b['words'][(i+1) % len(b['words'])]
            if left != right:
                pairs.append({'material': left + ' ' + right, 'fields': [a['field'], b['field']], 'method': 'cross-field juxtaposition'})
    return {'fields': fields, 'construction_seeds': pairs, 'status': 'RAW_MATERIAL_NOT_RECOMMENDATIONS'}


def run_adaptive(brief, model, target=3, max_rounds=2):
    from scripts.naming_engine import prepare, pool, review_request, select
    from scripts.name_audit import compact
    if type(target) is not int or not 1 <= target <= 5 or type(max_rounds) is not int or not 1 <= max_rounds <= 3:
        raise ValueError('target must be 1-5 and max_rounds 1-3')
    material = seeds(brief)
    seen, finalists, history, feedback = [], [], [], []
    for round_number in range(1, max_rounds+1):
        rejected = list(dict.fromkeys(brief.get('rejected', []) + seen))
        if len(rejected) > 300:
            break
        working = {**brief, 'rejected': rejected}
        requests = prepare(working)
        for req in requests:
            req['round'] = round_number
            req['semantic_material'] = material
            req['feedback'] = feedback[-15:]
            req['instruction'] += ' Use raw material only as inspiration, never as mandatory words. Invent additional brief-specific associations. Address prior objections using different creative mechanisms.'
        batches = [model(req) for req in requests]
        state = pool(working, batches)
        for candidate in state['candidates']:
            candidate['sound_profile'] = sound_profile(candidate['name'])
        review = model(review_request(state)) if state['candidates'] else {'reviews': []}
        result = select(state, review)
        seen.extend(c['name'] for c in state['candidates'])
        feedback.extend(result['excluded'])
        added = 0
        for candidate in result['shortlist']:
            key = compact(candidate['name'])
            if any(candidate['territory'].casefold() == c['territory'].casefold() or key == compact(c['name']) or (min(len(key),len(compact(c['name']))) >= 4 and SequenceMatcher(None,key,compact(c['name']),autojunk=False).ratio() >= .8) for c in finalists):
                continue
            if len(finalists) == target:
                break
            finalists.append({**candidate, 'round': round_number})
            added += 1
        history.append({'round': round_number, 'reviewed': len(state['candidates']), 'added': added, 'excluded': result['excluded']})
        if len(finalists) >= target:
            break
    return {'shortlist': finalists, 'rounds': history, 'target_reached': len(finalists) >= target,
            'legal_status': 'NOT_CLEARED', 'quality_validated': False, 'review_independence': 'NOT_ESTABLISHED'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Brief JSON with idea and optional concepts')
    args = parser.parse_args()
    with open(args.input, encoding='utf-8') as f:
        print(json.dumps(seeds(json.load(f)), ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc))
