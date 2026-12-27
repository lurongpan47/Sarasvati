"""``srs`` — Sarasvatī platform command line.

T01 scaffold. Every subcommand below is declared in SPEC §13.3 but not yet
implemented; each one exits non-zero with a pointer to the task that will
implement it. A command that silently did nothing, or printed a cheerful
message and returned 0, would be worse than one that refuses: downstream
automation would read success where no work happened.

Implemented here: ``--help`` and ``--version`` only. That is exactly what
T01's done_when asks for ("srs --help 可运行").

Standard library only — SPEC §4 requires verifying a package's current
version and licence before adding it, so dependencies arrive with the task
that needs them, not in the scaffold.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from . import __version__

# subcommand -> (help text, implementing task id)
COMMANDS: dict[str, tuple[str, str]] = {
    "fetch": ("取回原始快照 · fetch a raw snapshot from a source", "T08"),
    "ingest": ("解析并写入候选记录 · parse a snapshot into candidate records", "T06"),
    "resolve": ("运行实体对齐 · run entity resolution", "T10"),
    "review": ("导出或回填人工复核结果 · export/apply human review", "T10"),
    "build": ("生成全部构建产物 · build sqlite, parquet, search shards", "T12"),
    "lint-licences": ("许可检查 · fail if any record exceeds its source's allowed ops", "T04"),
    "eval": ("运行评测 · run the four evaluation suites", "T14"),
    "ask": ("本地问答 · local retrieval-augmented answer", "T17"),
    "release": ("打包发布物并更新清单 · package a release and update the manifest", "T18"),
}


class _NotImplementedYet(SystemExit):
    """Exit non-zero so callers and CI cannot mistake a stub for success."""


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="srs",
        description=(
            "Sarasvatī platform CLI. Design authority: platform/SPEC.md. "
            "Task source: platform/TASKS.json."
        ),
        epilog=(
            "Scaffold stage (T01): subcommands are declared but not implemented; "
            "each exits non-zero naming the task that will implement it."
        ),
    )
    parser.add_argument("--version", action="version", version=f"srs {__version__}")
    sub = parser.add_subparsers(dest="command", metavar="<command>")
    for name, (help_text, task) in COMMANDS.items():
        p = sub.add_parser(name, help=f"{help_text}  [{task}]", add_help=True)
        p.add_argument("args", nargs="*", help=argparse.SUPPRESS)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    ns = parser.parse_args(argv)

    if not ns.command:
        parser.print_help()
        return 0

    help_text, task = COMMANDS[ns.command]
    print(
        f"srs {ns.command}: not implemented yet (scaffold stage T01).\n"
        f"  purpose: {help_text}\n"
        f"  will be implemented by: {task}\n"
        f"  see: platform/SPEC.md, platform/TASKS.json",
        file=sys.stderr,
    )
    raise _NotImplementedYet(2)


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
