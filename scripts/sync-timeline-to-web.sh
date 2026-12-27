#!/usr/bin/env bash
# Sarasvatī · sync timeline data from the canonical repo into the website repo.
# The main repo (~/Sarasvati) owns the data. The site repo only ever receives a copy.
# Idempotent: re-running with no upstream change produces no diff.
set -euo pipefail

SRC="${SARASVATI_REPO:-$HOME/Sarasvati}/docs/timeline-data"
DST="${SARASVATI_WEB:-$HOME/sarasvati-web}/src/data/timeline"

[ -d "$SRC" ] || { echo "FATAL: source $SRC missing"; exit 1; }
mkdir -p "$DST"

for f in traditions.jsonl events.jsonl; do
  [ -f "$SRC/$f" ] || { echo "FATAL: $SRC/$f missing"; exit 1; }
  cp "$SRC/$f" "$DST/$f"
done

# Provenance stamp so the site can state which upstream commit it rendered.
UPSTREAM_SHA=$(git -C "${SARASVATI_REPO:-$HOME/Sarasvati}" rev-parse --short HEAD 2>/dev/null || echo unknown)
N_EVENTS=$(wc -l < "$DST/events.jsonl" | tr -d ' ')
N_TRAD=$(wc -l < "$DST/traditions.jsonl" | tr -d ' ')
cat > "$DST/provenance.json" <<JSON
{
  "upstream_repo": "lurongpan47/Sarasvati",
  "upstream_commit": "$UPSTREAM_SHA",
  "synced_at": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "events": $N_EVENTS,
  "traditions": $N_TRAD,
  "source_of_truth": "docs/timeline-data/events.jsonl",
  "license": "CC BY-SA 4.0"
}
JSON

echo "synced: $N_EVENTS events, $N_TRAD traditions, upstream $UPSTREAM_SHA"
