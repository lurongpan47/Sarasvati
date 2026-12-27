# Sarasvatī platform

Union catalogue, text layer, alignment and retrieval over the eight-branch
Buddhist canon archive.

- **Design authority:** [`SPEC.md`](SPEC.md) (Pan, v0.1, 2026-12-27)
- **Task source:** [`TASKS.json`](TASKS.json) — the *only* task source (SPEC §0.1, §17)
- **Status:** M0 scaffold. `srs --help` runs; every subcommand is a stub that
  exits non-zero naming the task that will implement it.

## Layout

```
SPEC.md                 design authority (do not edit: SPEC §17 gate)
TASKS.json              task list, verbatim from SPEC Appendix A
schemas/                JSON Schema (T02)
sarasvati_platform/     Python package
  connectors/ normalize/ resolve/ textlayer/ index/ ai/ api/ mcp/
  cli.py                `srs` entry point
eval/                   evaluation suites (T14)
tests/
```

`catalog/` (fact source, committed) and `data/` (derived, gitignored) live at
the repository root, per SPEC §4.

## Develop

```sh
cd platform
python3 -m pytest tests -q          # no install needed
pip install -e '.[dev]'             # optional, provides the `srs` command
```

## Conventions

- Dependencies are empty by default. SPEC §4 requires verifying a package's
  current version and licence before adding it, so each dependency arrives
  with the task that needs it.
- Branch codes must stay identical to `docs/timeline-data/traditions.jsonl`;
  `tests/test_scaffold.py` enforces this rather than trusting it.
- Licence follows the repository (CC BY-SA 4.0) until Pan rules on D1.
