"""T01 scaffold tests.

These assert the two things T01 actually promises: that ``srs --help`` runs,
and that no stub subcommand can be mistaken for completed work.
"""

from __future__ import annotations

import json
import pathlib

import pytest

from sarasvati_platform import BRANCHES, __version__
from sarasvati_platform.cli import COMMANDS, main

REPO = pathlib.Path(__file__).resolve().parents[2]


def test_help_runs_and_exits_zero(capsys):
    # T01 done_when: "srs --help 可运行"
    with pytest.raises(SystemExit) as exc:
        main(["--help"])
    assert exc.value.code == 0
    assert "Sarasvatī platform CLI" in capsys.readouterr().out


def test_bare_invocation_prints_help():
    assert main([]) == 0


@pytest.mark.parametrize("command", sorted(COMMANDS))
def test_stub_subcommands_fail_loudly(command, capsys):
    """A stub must never exit 0.

    If it did, CI or a later task could read 'srs build' succeeding and
    conclude the build products exist.
    """
    with pytest.raises(SystemExit) as exc:
        main([command])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "not implemented yet" in err
    assert COMMANDS[command][1] in err  # names the implementing task


def test_declared_commands_match_spec_13_3():
    """SPEC §13.3 lists the CLI surface. Keep them in step."""
    expected = {
        "fetch", "ingest", "resolve", "review", "build",
        "lint-licences", "eval", "ask", "release",
    }
    assert set(COMMANDS) == expected


def test_branches_match_timeline_traditions():
    """SPEC §5.4: branch codes must equal traditions.jsonl ids, exactly.

    The catalogue and the published timeline would silently disagree about
    what 'silkroad' means if these drifted, so this is checked, not trusted.
    """
    path = REPO / "docs" / "timeline-data" / "traditions.jsonl"
    ids = tuple(
        json.loads(line)["id"]
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    )
    assert ids == BRANCHES


def test_tasks_json_is_valid_and_matches_spec_appendix_a():
    path = REPO / "platform" / "TASKS.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["_schema"] == "sarasvati.platform.tasks.v1"
    ids = [t["id"] for t in data["tasks"]]
    assert ids == [f"T{n:02d}" for n in range(20)]
    assert len(set(ids)) == len(ids)
    # every dependency must refer to a real task
    known = set(ids)
    for t in data["tasks"]:
        assert set(t["depends_on"]) <= known, t["id"]
        assert t["status"] in {"pending", "done", "blocked"}


def test_version_is_consistent():
    assert __version__ == "0.0.1"
