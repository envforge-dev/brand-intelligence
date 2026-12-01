# Brand Intelligence

Portable AI naming and brand strategy, v0.8.0. No required API, runtime or model provider.

## Start here — one link for AI assistants

**[AI.md — complete instructions and executable engine](AI.md)** ([raw text](https://raw.githubusercontent.com/envforge-dev/brand-intelligence/main/AI.md)). One fetch contains the entire core engine. [Standalone Python](portable_engine.py) · [AI resource index](llms.txt) · [Download repository ZIP](https://github.com/envforge-dev/brand-intelligence/archive/refs/heads/main.zip).

For assistants with Python, run `python3 portable_engine.py discover examples/engine-brief.json` or use the staged workflow in AI.md. If network access is unavailable, upload AI.md or the repository ZIP. Chat-only assistants can follow the manual fallback. No repository can guarantee access through a host's network restrictions.

## Use with any AI
For ordinary chat assistants, download or copy [the self-contained universal prompt](universal/MASTER-PROMPT.md). No Git, terminal, plugins or skill installation required.


Open [SKILL.md](SKILL.md), copy its contents into your assistant or upload it with the relevant reference files. Ask: "Use Brand Intelligence to name my business. Here is my brief." For Agent Skills-compatible clients, install the repository as a skill named brand-intelligence using your client's documented installation method. Native compatibility is not yet tested.

## Modes
Quick naming, professional naming, rename/audit, portfolio naming architecture, preliminary verification, and brand messaging. Online research is optional; offline results are explicitly unverified.

## Resources
- [Creative methods](references/creative.md)
- [Research protocol](references/research.md)
- [Evaluation and decision](references/evaluation.md)
- [Brand strategy and architecture](references/strategy.md)
- [Templates](references/templates.md)
- [Benchmark protocol](benchmarks/README.md)
- [Source acknowledgement](NOTICE.md)

Optional deterministic lint: python3 scripts/lint_names.py candidates.json
Optional structured evaluation: python3 scripts/evaluate.py examples/evaluation.json

Tests: python3 -m unittest discover -s tests

This is an initial implementation, not a proven improvement over other projects. Trademark screening is preliminary, not legal advice. Never publish a confidential brief to a public repository.

## Improvements in v0.2
Evidence-aware scorecard, strict hard gates, multilingual normalization, practical user testing and a standalone prompt. See [CHANGELOG.md](CHANGELOG.md).

## v0.3: creative quality overhaul
Mandatory [creative selection protocol](references/creative-selection.md), taste calibration, category-specific anti-patterns, shortlist-only presentation and recovery from rejected suggestions. Works with a typed idea or an uploaded business document when the assistant supports it. Quality gains are hypotheses pending blind evaluation.

## v0.4 creative intelligence
[Taste calibration](references/taste.md), [creative laboratory](references/creative-lab.md), [critic](references/critic.md), [branding package](references/brand-report.md). Optional local rejection history: `python3 scripts/session.py examples/session.json examples/candidates.json`. No automatic memory or remote data storage. [Experiment plan](benchmarks/experiment.md).

## v0.5 naming craft
A shorter standalone prompt, phrase-brand workshop, explicit taste diagnostics and strict name-only review. [Naming craft](references/naming-craft.md) supersedes earlier creative workflow defaults. Optional pattern warning tool: `python3 scripts/name_audit.py examples/name-audit.json`. Warnings are heuristic, not a creativity or trademark verdict. See [regression cases](benchmarks/naming-craft-regressions.md).

## v0.6 runnable naming engine
[Engine guide](references/engine.md) and [Python implementation](scripts/naming_engine.py). Run `python3 -m scripts.naming_engine prepare examples/engine-brief.json` from the repository root. Host AI supplies language generation; engine manages separate batches, criticism and shortlist selection. Optional automatic provider adapter uses JSON stdin/stdout. No bundled model; no mandatory API. Real-model creative performance is not yet benchmarked.

## v0.7 semantic creative engine
[Creative engine](scripts/creative_engine.py) adds curated English concept discovery, cross-field construction seeds, approximate syllable analysis and bounded feedback-driven regeneration. Preview raw material with `python3 -m scripts.creative_engine examples/engine-brief.json`. See [engine guide](references/engine.md) for adaptive model execution. These are heuristic tools, not a trained model or verified multilingual dictionary.

## v0.8 portable distribution
`python3 tools/build_portable.py` regenerates the standalone engine and AI.md from canonical sources. `python3 tools/build_portable.py --check` verifies byte-for-byte sync. Unit tests check generated-file freshness and behavior parity.
