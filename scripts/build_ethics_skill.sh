#!/usr/bin/env bash
# build_ethics_skill.sh
# For the U.S. five-file layout only. Use scripts/international.py elsewhere.
#
# Helper that scaffolds a new ethics-check-<xx> skill directory from a
# pre-extracted markdown bundle. It scaffolds the directory structure, splits the text into the 5 reference files,
# and creates empty placeholders for `SKILL.md` and `opinions-index.md` that
# the AI agent must fill in.
#
# Usage:
#   bash scripts/build_ethics_skill.sh <state_abbr> <bundle_path> <output_parent_dir> \
#     <rpc_start> <rpc_end> \
#     <admin_start> <admin_end> \
#     <disc_start> <disc_end> \
#     <opinions_start> <opinions_end>
#
# Example (hypothetical Utah bundle):
#   bash scripts/build_ethics_skill.sh ut ~/Downloads/ut_ethics_bundle.md ~/Workspace \
#     93 1400  1401 3200  3201 3800  3801 19000
#
# The generated folder is:
#   <output_parent_dir>/ethics-check-<xx>/
#     ├── SKILL.md                 (stub — the AI agent fills from the template)
#     ├── references/
#     │   ├── rpc.md               (sliced from bundle)
#     │   ├── admission-discipline.md
#     │   ├── disciplinary-procedure.md
#     │   ├── opinions-full.md
#     │   └── opinions-index.md    (stub — the AI agent hand-builds)
#
# After running this script, invoke your AI agent with the ethics-check-skill-creator
# skill to fill in SKILL.md and opinions-index.md from the references and the
# state-specific notes.

set -euo pipefail

if [[ $# -ne 11 ]]; then
    echo "Usage: $0 <state_abbr> <bundle_path> <output_parent_dir> \\" >&2
    echo "         <rpc_start> <rpc_end> <admin_start> <admin_end> \\" >&2
    echo "         <disc_start> <disc_end> <opinions_start> <opinions_end>" >&2
    exit 1
fi

STATE="$1"
BUNDLE="$2"
PARENT="$3"
RPC_START="$4"
RPC_END="$5"
ADMIN_START="$6"
ADMIN_END="$7"
DISC_START="$8"
DISC_END="$9"
OP_START="${10}"
OP_END="${11}"

SKILL_DIR="$PARENT/ethics-check-$STATE"
REF_DIR="$SKILL_DIR/references"

if [[ ! "$STATE" =~ ^[a-z]{2}$ || ! -f "$BUNDLE" || ! -r "$BUNDLE" ]]; then
    echo "Supply a U.S. two-letter code and a readable Markdown bundle. For other jurisdictions use scripts/international.py." >&2
    exit 1
fi

# Check all four inclusive ranges before creating anything. Bundles may place
# disciplinary procedure before the court rules, so sort ranges for overlap.
python3 -I - "$BUNDLE" "${@:4}" <<'PYTHON'
import sys
from pathlib import Path
with Path(sys.argv[1]).open('rb') as source:
    lines = sum(1 for _ in source)
values = sys.argv[2:]
if any(not v.isascii() or not v.isdecimal() or v.startswith("0") for v in values):
    sys.exit("Line numbers must be positive decimal integers without leading zeros.")
bounds = list(map(int, values))
last = 0
for start, end in sorted(zip(bounds[::2], bounds[1::2])):
    if not last < start <= end <= lines:
        sys.exit(f"Invalid, overlapping or out-of-bounds range {start}-{end} in {lines} lines.")
    last = end
PYTHON

mkdir -p "$PARENT"
mkdir "$SKILL_DIR"  # Never overwrite an existing build.
mkdir "$REF_DIR"

echo "Slicing bundle into $REF_DIR/..."
sed -n "${RPC_START},${RPC_END}p"   "$BUNDLE" > "$REF_DIR/rpc.md"
sed -n "${ADMIN_START},${ADMIN_END}p" "$BUNDLE" > "$REF_DIR/admission-discipline.md"
sed -n "${DISC_START},${DISC_END}p"   "$BUNDLE" > "$REF_DIR/disciplinary-procedure.md"
sed -n "${OP_START},${OP_END}p"       "$BUNDLE" > "$REF_DIR/opinions-full.md"

# Create a stub opinions-index.md that the AI agent will fill in
cat > "$REF_DIR/opinions-index.md" <<'EOF'
# TODO — Ethics Opinions Index

This file is a stub. The ethics-check-skill-creator must populate it by:
1. Enumerating every opinion section in `opinions-full.md`.
2. Building the number → title → year → topic → rules-implicated table.
3. Building the topic cross-reference.
4. Adding reliability notes (revisions, renumberings, superseded opinions).

See `ethics-check-skill-creator/references/output-skill-template.md` for the structure.
EOF

# Create a stub SKILL.md that the AI agent will fill in
cat > "$SKILL_DIR/SKILL.md" <<EOF
---
name: ethics-check-$STATE
description: STUB — fill in per ethics-check-skill-creator/references/output-skill-template.md
---

# STUB

This SKILL.md is a stub. Use the ethics-check-skill-creator skill to fill it in from the
output-skill-template.md, replacing every <PLACEHOLDER> token with state-specific content.

References are already populated:

- references/rpc.md
- references/admission-discipline.md
- references/disciplinary-procedure.md
- references/opinions-full.md
- references/opinions-index.md (still a stub — build the index)
EOF

echo ""
echo "Scaffold complete:"
find "$SKILL_DIR" -type f -print | sort

echo "Fill SKILL.md and opinions-index.md, document gaps and verify the references."
echo "Then run python3 scripts/package_skill.py with the skill folder and output directory."
