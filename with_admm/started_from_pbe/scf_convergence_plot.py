"""SCF convergence of the current CP2K master and of the pull request, one panel per material.
usage: plot.py <histories.txt> <folder of the figures>"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, LogLocator, MultipleLocator, NullFormatter

matplotlib.rcParams.update({"font.family": "Liberation Sans", "font.size": 10, "mathtext.fontset": "custom",
                            "mathtext.rm": "Liberation Sans", "mathtext.it": "Liberation Sans:italic"})
runs = {}
for line in open(sys.argv[1]):
    if line.startswith("HIST "):
        w = line.split()
        runs[w[1]] = [(int(s), float(r), float(e)) for s, r, e in (x.split(":") for x in w[2:])]
MASTER, PR = ("Current CP2K master", "#d55e00"), ("This pull request", "#0072b2")


def panel(ax, title, curves, threshold, xstep):
    for (label, colour), name, style in curves:
        h = runs.get(name, [])
        if not h:
            print("missing", name)
            continue
        ax.plot([x[0] for x in h], [x[1] for x in h], color=colour, ls=style, lw=1.3, label=label)
        ax.plot(h[-1][0], h[-1][1], "o" if h[-1][1] <= threshold else "x", color=colour, ms=5, mew=1.6, clip_on=False, zorder=5)
    ax.axhline(threshold, color="black", lw=0.8, ls=":")
    ax.set_yscale("log")
    ax.set_ylim(threshold / 5, 20)
    ax.yaxis.set_major_locator(FixedLocator([10.0**i for i in range(-8, 2, 2)]))
    ax.yaxis.set_minor_locator(LogLocator(subs=(1.0,), numticks=20))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.xaxis.set_major_locator(MultipleLocator(xstep))
    ax.set_xlim(left=0)
    ax.grid(True, color="0.85", lw=0.5)
    ax.grid(True, which="minor", color="0.93", lw=0.4)
    ax.set_axisbelow(True)
    ax.set_title(title, loc="left", fontsize=10)


def finish(fig, name, ncol=4):
    seen = {}
    for a in fig.axes:
        for h, l in zip(*a.get_legend_handles_labels()):
            seen.setdefault(l, h)
    for marker, text in (("o", "Converged"), ("x", "Not converged")):
        seen[text] = plt.Line2D([], [], color="black", marker=marker, ls="", ms=5, mew=1.6)
    fig.legend(seen.values(), seen.keys(), loc="upper center", ncol=ncol, frameon=True, fancybox=False,
               edgecolor="black", facecolor="white", framealpha=1)
    fig.savefig(f"{sys.argv[2]}/{name}.png", dpi=200)
    fig.savefig(f"{sys.argv[2]}/{name}.pdf")


old, new = (sys.argv[3:5] if len(sys.argv) > 4 else ("final/master_2jan", "final/pr_2jan"))
zno = sys.argv[5:7] if len(sys.argv) > 6 else ("../../zno_oh/final_master_2jan", "../../zno_oh/final_pr_2jan")
systems = [("CoO", "CoO", 50), ("FeF2", "FeF$_2$", 50), ("Co_fcc", "Co (fcc)", 50), ("NiF2", "NiF$_2$", 20),
           ("CrI3_monolayer", "CrI$_3$ monolayer", 20), ("CrO2", "CrO$_2$", 20), ("MnF2", "MnF$_2$", 5), ("MnO", "MnO", 5)]
fig, axes = plt.subplots(3, 3, figsize=(7.5, 7.2))
for i, (s, t, dx) in enumerate(systems):
    panel(axes.flat[i], f"({'abcdefghi'[i]}) {t}", [(MASTER, f"{old}/{s}/0.4", "-"), (PR, f"{new}/{s}/0.4", "-")], 1e-7, dx)
panel(axes.flat[8], "(i) ZnO with OH (#6473)", [(MASTER, zno[0], "-"), (PR, zno[1], "-")], 5e-6, 50)
for a in axes[-1]:
    a.set_xlabel("SCF step")
for a in axes[:, 0]:
    a.set_ylabel("Largest change of $P$")
fig.tight_layout(rect=(0, 0, 1, 0.95))
finish(fig, "scf_convergence_materials")

old, new = sys.argv[7:9] if len(sys.argv) > 8 else ("ordered/master_2jan", "ordered/pr_2jan")
fig, axes = plt.subplots(1, 2, figsize=(7.5, 3.0))
panel(axes[0], "(a) Ni (fcc)", [(MASTER, f"{old}/Ni/0.4", "-"), (PR, f"{new}/Ni/0.4", "-")], 1e-7, 20)
panel(axes[1], "(b) Ni slab", [(MASTER, f"{old}/Ni_slab/0.4", "-"), (PR, f"{new}/Ni_slab/0.4", "-")], 1e-7, 100)
for a in axes:
    a.set_xlabel("SCF step")
axes[0].set_ylabel("Largest change of $P$")
fig.tight_layout(rect=(0, 0, 1, 0.9))
finish(fig, "scf_convergence_nickel")
