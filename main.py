"""SOL Tomorrow r3: short through the $58.80 floor on a hot CPI print.

Mechanism change vs r2 (long the floor, rank 1402/2970): the post-hike
rally is already fading - SOL slipped from the Dec 9 close of $62.36 to
~$59.60-60.90, buyers twice failed above $62, and the board is crowded
with longs ($61.50 / $62.40 / $64 / $64.20). The fresh angle is the flip:
tonight's CPI (Dec 10, 8:30am ET) prints hot, the three-day floor
(lows Dec 7 $58.94, Dec 8 $58.58, Dec 9 $58.88) breaks, and the buyers
who held it turn sellers.

Tournament (specificity/surprise/freshness, max 15): C4 long-the-bounce
9; C2 short to $59.50 12; C3 short to $57.90 on dots 13; C1/C5 short
through $58.80 on hot CPI 14 - winner, C1 chosen for the cleaner
single catalyst (CPI tonight) over C5's double clause.
"""

import os

LINE = "SOL closes below $58.80 tomorrow when tonight's CPI prints hot and sellers break the floor buyers defended three days running."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
