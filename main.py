import os

TEXT = "fix: renamed all TODOs to DONE across 214 files, backlog is officially clear"

# Gate the competition seals: 1 line, 1-140 chars, not only whitespace.
# (Official gate is in RULES.txt, unread — kit extraction blocked; 76 chars
# sits inside every plausible sibling gate: 1-140 Best Excuse, 1-199 Cat Review.)
assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"
assert "\n" not in TEXT and TEXT.strip(), "entry must be a single non-blank line"
TEXT.encode("ascii")  # ASCII-clean output only

out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
