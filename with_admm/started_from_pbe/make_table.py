"""Table of all runs: SCF steps, last convergence, energy. usage: make_table.py <folder started_from_pbe>"""
import re, sys
from pathlib import Path
root = Path(sys.argv[1])
rows = []
for f in sorted(root.glob("**/run.out")):
    if "start_pbe" in str(f): continue
    t = f.read_text(errors="replace")
    l = [x.split() for x in t.splitlines() if re.match(r"^ +\d+ (Broy|NoMix)", x)]
    if l:
        rows.append((str(f.parent.relative_to(root)), l[-1][0], "yes" if "SCF run converged" in t else "no", l[-1][-3], l[-1][-2]))
print("| Run | SCF steps | Converged | Last convergence | Energy (Hartree) |\n|---|---|---|---|---|")
for r in rows:
    print(f"| {r[0]} | {r[1]} | {r[2]} | {float(r[3]):.0E} | {float(r[4]):.6f} |")
