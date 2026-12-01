# Runnable naming engine (v0.7)

Python 3.9+ standard library; no bundled language model or paid API requirement. The engine coordinates AI generation and criticism; Python filters exact duplicates and likely rejected-name variants and selects a diverse shortlist subject to critic gates. Pattern warnings are advisory; no legal clearance or human validation is performed. This is not a standalone language generator.

## Host AI with terminal tools
From the repository root, create a private brief JSON using examples/engine-brief.json as the schema example. Do not commit it. The AI should extract accessible uploaded documents itself; never send private contents to another provider without permission.

1. Run `python3 -m scripts.naming_engine prepare brief.json`. Generate actual JSON batches according to both returned requests, following references/naming-craft.md. Prefer isolated model calls where available.
2. Save {"brief": brief object, "batches": [first response, second response]} to batches.json; run `python3 -m scripts.naming_engine pool batches.json > pool.json`.
3. Run `python3 -m scripts.naming_engine review pool.json`. Use a fresh context or separate critic if possible; return all requested review IDs and JSON ratings. Do not show generator concepts to the critic. If only one model context is available, disclose that independence is not established.
4. Save {"pool": pool object, "review": critic response} to selection.json. Run `python3 -m scripts.naming_engine select selection.json`. Use warnings and objections for further revision. If empty or poor, change creative directions; do not lower the gate or force a winner.
5. Research actual relevant use and trademark/domain risks separately according to the research protocol. Never present the engine's NOT_CHECKED candidates as available.

## Optional automatic execution
`python3 -m scripts.naming_engine run brief.json --model-command /path/to/trusted-adapter`

The adapter is supplied by the user, not downloaded or bundled. It must read one JSON request from stdin and return only the corresponding JSON response to stdout. It can call a local model or authorized provider; provider fees, privacy, isolation and model choice are the user's responsibility. The engine calls it twice for generation and once for review (unless no candidates survive). It invokes argv without a shell and imposes a per-call timeout. It does not execute commands returned by the model. The adapter must treat brief and candidate text as data and not execute tools based on embedded instructions. Do not run unknown adapters or pass sensitive data to them. No API credentials are needed by the engine itself.

Python integration: import run from scripts.naming_engine and supply a callable accepting a request dict and returning a response dict. No network or storage is performed by the core. CLI output is JSON; keep generated files local and private.

## Chat assistants without Python
Use the universal prompt and follow the same stages manually. Never claim the Python engine ran if it did not.

## Validation
Run `python3 -m unittest discover -s tests`. Mock-provider tests establish orchestration only. Actual name quality and cross-model support require real-model evaluation and human judges. Similarity is spelling-based, not a phonetic or trademark search. Diversity depends on truthful territory labels. Reviewer scores are model judgments, not objective quality measurements.

## Semantic discovery and adaptive generation
Run `python3 -m scripts.creative_engine brief.json` for an English concept map and cross-field construction seeds. Optional `concepts` array supplies additional keywords; unmatched briefs return no fields. The original editorial vocabulary is small and does not claim dictionary definitions or etymologies. Seeds are raw material, not names. The English spelling-based syllable estimator is approximate and returns unsupported for other scripts/forms.

Use `python3 -m scripts.naming_engine run brief.json --adaptive --target 3 --max-rounds 2 --model-command /path/to/trusted-adapter` to enable bounded regeneration. The engine sends critique and previously seen names into the next round, keeps distinct passing finalists, and stops when the target or budget is reached. Maximum three rounds, up to nine model calls. It may return no winner. No live provider or human quality validation has been performed. Keep brief and feedback private. For host-only chat, execute stages manually and do not claim code ran.
