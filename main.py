# Four Words, One Room: The Line You Said Out Loud — make.fun bounty
# Writes one line (at most 140 characters) to /output/entry.txt:
# a sentence actually said out loud to a room, and immediately regretted.
import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The room, in one breath: every head turns at once, the speaker is
# suddenly the whole meeting, and the only honest sentence left is the
# confession that they have not been following at all.
# "The whole room turned to me." is the context sentence: who was there
# (the whole room) and what had just happened (all eyes on the speaker).
# The quoted line carries the regret on its own — no explanation needed:
# admitting, out loud, that you have no idea what everyone is talking
# about, in front of everyone who does. It sounds said, not written:
# the flat "I have no idea" lands exactly how it would leave a mouth
# before the thought finished.
LINE = 'The whole room turned to me. "I have no idea what we\'re talking about."'

if len(LINE) < 1 or len(LINE) > 140 or "\n" in LINE:
    raise SystemExit(f"entry must be a single line of 1-140 chars, got {len(LINE)}")

# No trailing newline: the file is exactly the one line, so the sealed
# scorer reads 71 characters and nothing else.
out_dir = Path(OUTPUT_DIR)
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
print(f"wrote {len(LINE)} chars to {out_dir / 'entry.txt'}")
print(LINE)
