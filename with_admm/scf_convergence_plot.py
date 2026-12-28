"""Largest change of the density matrix per SCF step with ADMM, current CP2K master against the pull request."""
import re, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, LogLocator
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9})
PANELS = [("azurin_four_ligands", "(a) Azurin, Cu site (39 atoms)", 20), ("multicopper_oxidase_four_ligands", "(b) Multicopper oxidase, Cu site (39 atoms)", 20),
          ("NiO/alpha_0.2", "(c) NiO, 4×4×4 k-points", 20), ("Ni/alpha_0.2", "(d) Ni, 8×8×8 k-points", 50)]
def history(path):
    rows = [l.split() for l in open(path) if re.match(r"^ +\d+ Broy", l)]
    return [int(r[0]) for r in rows], [max(float(r[4]), 1e-8) for r in rows]
fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2), sharey=True)
for ax, (name, title, dx) in zip(axes.flat, PANELS):
    for version, colour, label in (("master", "tab:red", "Current CP2K master"), ("pull_request", "tab:blue", "This pull request")):
        ax.semilogy(*history(f"{name}/{version}/run.out"), color=colour, lw=1.4, label=label)
    ax.axhline(1e-7, color="black", lw=0.8, ls="--")
    ax.set_ylim(3e-8, 3e3); ax.set_xlim(left=0); ax.xaxis.set_major_locator(MultipleLocator(dx))
    ax.yaxis.set_major_locator(LogLocator(10, numticks=20)); ax.set_axisbelow(True); ax.grid(True, color="0.85", lw=0.5)
    ax.text(0.02, 0.96, title, transform=ax.transAxes, va="top", fontweight="bold", fontsize=8.5, bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlabel("SCF step"); ax.tick_params(labelleft=True)
for ax in axes[:, 0]: ax.set_ylabel("Largest change of the density matrix")
axes[0, 0].legend(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1, loc="upper right", bbox_to_anchor=(1, 0.88), fontsize=8)
fig.tight_layout(); fig.savefig("scf_convergence.png", dpi=200)
