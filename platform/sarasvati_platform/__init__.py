"""Sarasvatī platform.

Union catalogue, text layer, alignment and retrieval over the eight-branch
Buddhist canon archive. Design authority: ``platform/SPEC.md``.

Nothing here invents tasks. The only task source is ``platform/TASKS.json``
(SPEC §0.1, §17).
"""

__version__ = "0.0.1"

# Eight branch codes. SPEC §5.4 requires these to match
# docs/timeline-data/traditions.jsonl `id` values exactly. Verified against
# that file on 2026-12-27; `platform/tests/test_branches.py` re-checks it so
# the two cannot silently drift apart.
BRANCHES = (
    "india",
    "sanskrit",
    "pali",
    "seasia",
    "silkroad",
    "chinese",
    "sinosphere",
    "tibetan",
)

__all__ = ["__version__", "BRANCHES"]
