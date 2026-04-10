"""
convergence_plots.py
=====================
Produces 5 mesh convergence plots and a summary CSV for a single
turbulence model mesh sensitivity study.

Metrics:
  1. Drag coefficient Cd
  2. Lift coefficient Cl
  3. Wall y+ on Tower-Body (average with min/max band)
  4. Minimum surface pressure coefficient Cp,min
  5. Computation time (wall-clock seconds)

HOW TO USE FOR A DIFFERENT MODEL
---------------------------------
Only edit the block marked  ── USER CONFIG ──  below.
Everything else (axis scaling, styling, output naming) is automatic.

Supported models (set MODEL_NAME to one of these exactly):
  "k-epsilon"           -> k-varepsilon standard
  "k-omega-sst"         -> k-omega SST
  "rke"                 -> Realizable k-varepsilon

Output files are named automatically, e.g.:
  Fig_conv_Cd_k-epsilon.png
  convergence_summary_k-epsilon.csv
"""

import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib as mpl
import matplotlib.pyplot as plt

# ══════════════════════════════════════════════════════════════════════════
# ── USER CONFIG — edit ONLY this block when switching models ──────────────
# ══════════════════════════════════════════════════════════════════════════

MODEL_NAME  = "rke"   # used in titles, file names, legend labels
                            # options: "k-epsilon" | "k-omega-sst" | "rke"

# Output directory — defaults to this script's case folder for portability
BASE = Path(__file__).resolve().parent

# ── Mesh labels (display) and approximate cell counts ─────────────────────
# Adjust these for each model's actual mesh levels.
# For k-omega SST the near-wall layers make meshes finer than k-epsilon
# at the same nominal level — document this in the write-up.
MESH_LABELS = [
    "Mesh 1\n(40k)",
    "Mesh 2\n(70k)",
    "Mesh 3\n(370k)",
    "Mesh 4\n(650k)",   # renamed from Mesh 3.5 — edit label if needed
    "Mesh 5\n(1M)",     # renamed from Mesh 4
    "Mesh 6\n(3M)",
]
MESH_CELLS = [40_000, 70_000, 370_000, 650_000, 1_000_000, 3_000_000]

# ── Simulation results — paste values from your values_*.txt file ─────────
# NOTE: Mesh 4 (orig. 3.5) Cd/Cl/y+/time appear identical to Mesh 3
#       in the source file — please verify before final submission.
Cd     = np.array([1.22826,  1.22061,  1.19296,  1.18966,  1.14980, 1.14405])
Cl     = np.array([0.08656,  0.03553, -0.02046, -0.02276,  0.04482, 0.01815])

# Tower-Body y+ (min, max, average)
yp_min = np.array([ 15.27,   11.93,    3.03,     1.89,     1.38,    0.64])
yp_max = np.array([560.59,  598.57,  484.26,   418.09,   373.02,    256.05])
yp_avg = np.array([130.47,  112.39,   60.59,    54.13,    49.85,    33.71])

Cp_min = np.array([-0.6347, -0.5372, -0.5678,  -0.5557,  -0.5251,   -0.5407])

# Wall-clock time in seconds (from ExecutionTime in log.simpleFoam)
time_s = np.array([354,  388,  2540,   3536,   5974,    17951])

# Wind tunnel Cp_min reference (from TPU database, all faces)
WT_CP_MIN = -0.731

# ── Per-model colours — consistent across models in combined plots ─────────
# Change only if you need a specific palette.
MODEL_COLORS = {
    "k-epsilon"   : {"Cd": "#2166ac", "Cl": "#b2182b",
                     "Cp": "#762a83", "yp": "#2166ac",
                     "time": "#2166ac"},
    "k-omega-sst" : {"Cd": "#1a9641", "Cl": "#d7191c",
                     "Cp": "#e08214", "yp": "#1a9641",
                     "time": "#1a9641"},
    "rke"         : {"Cd": "#984ea3", "Cl": "#ff7f00",
                     "Cp": "#4dac26", "yp": "#984ea3",
                     "time": "#984ea3"},
}

# ── LaTeX-formatted model name for titles and legends ─────────────────────
MODEL_TEX = {
    "k-epsilon"   : r"$k$-$\varepsilon$",
    "k-omega-sst" : r"$k$-$\omega$ SST",
    "rke"         : r"Realizable $k$-$\varepsilon$",
}

# ══════════════════════════════════════════════════════════════════════════
# ── CONSTANTS — do not edit below this line ───────────────────────────────
# ══════════════════════════════════════════════════════════════════════════

OUT_DIR = BASE / "figures"
os.makedirs(OUT_DIR, exist_ok=True)

COLS   = MODEL_COLORS[MODEL_NAME]
TEX    = MODEL_TEX[MODEL_NAME]
x      = np.arange(len(MESH_LABELS))
ANNOT  = "#333333"

mpl.rcParams.update({
    "font.family"      : "serif",
    "font.serif"       : ["DejaVu Serif"],
    "mathtext.fontset" : "cm",
    "axes.labelsize"   : 11,
    "axes.titlesize"   : 11,
    "xtick.labelsize"  : 9,
    "ytick.labelsize"  : 9,
    "legend.fontsize"  : 9,
    "legend.framealpha": 0.9,
    "axes.linewidth"   : 0.8,
    "lines.linewidth"  : 1.8,
    "figure.dpi"       : 150,
    "savefig.dpi"      : 300,
    "savefig.bbox"     : "tight",
})

# ── Helpers ────────────────────────────────────────────────────────────────

def smart_ylim(vals, pad_frac=0.55, ref_vals=None):
    """
    Return (ymin, ymax) with symmetric fractional padding around the data
    range, extended to include any reference values (e.g. WT lines).
    Rounds limits outward to 2 significant figures.

    Parameters
    ----------
    vals      : array of data values
    pad_frac  : fraction of data range to add as padding on each side
    ref_vals  : additional scalar values (e.g. WT reference) to include
    """
    all_v = list(vals)
    if ref_vals is not None:
        all_v += list(ref_vals)
    lo, hi = min(all_v), max(all_v)
    span   = hi - lo if hi != lo else abs(hi) * 0.1 + 0.05
    pad    = span * pad_frac
    raw_lo = lo - pad
    raw_hi = hi + pad

    # Round outward to nearest "nice" step
    def floor_sig(v, n=2):
        if v == 0: return 0
        mag = 10 ** (np.floor(np.log10(abs(v))) - (n - 1))
        return np.floor(v / mag) * mag

    def ceil_sig(v, n=2):
        if v == 0: return 0
        mag = 10 ** (np.floor(np.log10(abs(v))) - (n - 1))
        return np.ceil(v / mag) * mag

    ymin = floor_sig(raw_lo) if raw_lo < 0 else ceil_sig(raw_lo)
    ymax = ceil_sig(raw_hi)  if raw_hi > 0 else floor_sig(raw_hi)

    # Safety: ensure data is actually inside the limits
    if ymin > lo: ymin = raw_lo
    if ymax < hi: ymax = raw_hi

    return ymin, ymax


def annotate_vals(ax, xvals, yvals, fmt="{:.4f}",
                  offset_frac=0.05, color=ANNOT):
    """Place value labels above (or below for negative) each point."""
    ylim = ax.get_ylim()
    span = ylim[1] - ylim[0]
    for xi, yi in zip(xvals, yvals):
        va     = "bottom"
        offset = span * offset_frac
        ax.text(xi, yi + offset, fmt.format(yi),
                ha="center", va=va, fontsize=8,
                color=color, fontweight="bold")


def pct_change_arrows(ax, xvals, yvals, color="#777777"):
    """Annotate percent change between consecutive mesh levels."""
    ylim = ax.get_ylim()
    span = ylim[1] - ylim[0]
    for i in range(1, len(yvals)):
        if yvals[i-1] == 0:
            continue
        pct = abs(yvals[i] - yvals[i-1]) / abs(yvals[i-1]) * 100
        mid_x = (xvals[i-1] + xvals[i]) / 2
        mid_y = (yvals[i-1] + yvals[i]) / 2
        ax.text(mid_x, mid_y + span * 0.08,
                rf"$\Delta={pct:.1f}\%$",
                ha="center", fontsize=7.5, color=color,
                bbox=dict(boxstyle="round,pad=0.15",
                          fc="white", ec="none", alpha=0.7))


def base_axes(title_metric, ylabel, figsize=(7.5, 4.8)):
    """Create a figure with standard axis formatting."""
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_title(
        rf"Mesh Convergence: {title_metric}"
        "\n"
        rf"{TEX} RANS,  $\theta=30^\circ$",
        fontsize=11, pad=10)
    ax.set_xlabel("Mesh level (approximate cell count)")
    ax.set_ylabel(ylabel)
    ax.set_xticks(x)
    ax.set_xticklabels(MESH_LABELS, fontsize=8.5)
    ax.grid(True, ls="--", alpha=0.35, zorder=0)
    return fig, ax


def save(fig, name):
    path = OUT_DIR / f"Fig_conv_{name}_{MODEL_NAME}.png"
    fig.savefig(path)
    print(f"  Saved: {path}")
    plt.close(fig)


# ══════════════════════════════════════════════════════════════════════════
# FIGURE 1 — Drag coefficient Cd
# ══════════════════════════════════════════════════════════════════════════
print("Plotting Cd ...")

fig, ax = base_axes(r"Drag Coefficient $C_d$",
                    r"Drag coefficient $C_d$ $[-]$")

col = COLS["Cd"]
ax.plot(x, Cd, color=col, marker="o", ms=8, zorder=4, lw=1.8,
        label=rf"{TEX} $C_d$")
ax.fill_between(x, Cd, min(Cd), alpha=0.08, color=col)

ymin, ymax = smart_ylim(Cd, pad_frac=0.55)
ax.set_ylim(ymin, ymax)

annotate_vals(ax, x, Cd, fmt="{:.4f}", color=col)
pct_change_arrows(ax, x, Cd)

ax.legend(loc="upper right")
save(fig, "Cd")

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 2 — Lift coefficient Cl
# ══════════════════════════════════════════════════════════════════════════
print("Plotting Cl ...")

fig, ax = base_axes(r"Lift Coefficient $C_l$",
                    r"Lift coefficient $C_l$ $[-]$")

col = COLS["Cl"]
ax.plot(x, Cl, color=col, marker="s", ms=8, zorder=4, lw=1.8,
        label=rf"{TEX} $C_l$")
ax.fill_between(x, Cl, 0, alpha=0.08, color=col)
ax.axhline(0, color="k", lw=0.8, ls="--", alpha=0.5,
           label="Zero reference")

ymin, ymax = smart_ylim(Cl, pad_frac=0.55, ref_vals=[0])
ax.set_ylim(ymin, ymax)

annotate_vals(ax, x, Cl, fmt="{:.4f}", color=col)
pct_change_arrows(ax, x, Cl)

# Physical note — Cl near zero expected for square section at oblique angle
ax.text(0.02, 0.05,
        r"$C_l \approx 0$ expected for symmetric cross-section;" + "\n"
        r"non-zero values reflect oblique incidence ($\theta=30^\circ$)",
        transform=ax.transAxes, fontsize=7.5, color="#555555",
        bbox=dict(boxstyle="round,pad=0.3", fc="lightyellow",
                  ec="grey", alpha=0.8))

ax.legend(loc="upper right")
save(fig, "Cl")

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 3 — Wall y+ on Tower-Body
# ══════════════════════════════════════════════════════════════════════════
print("Plotting y+ ...")

fig, ax = base_axes(r"Wall $y^+$ on Building Surface",
                    r"Wall $y^+$ on Tower-Body $[-]$",
                    figsize=(7.5, 5.2))

col = COLS["yp"]
ax.fill_between(x, yp_min, yp_max, alpha=0.15, color=col,
                label=r"$y^+$ range (min to max)")
ax.plot(x, yp_avg, color=col, marker="D", ms=8, zorder=5, lw=1.8,
        label=r"$y^+$ average")
ax.plot(x, yp_min, color=col, lw=0.9, ls=":", zorder=3)
ax.plot(x, yp_max, color=col, lw=0.9, ls=":", zorder=3)

ax.axhline(30,  color="#d6604d", lw=1.5, ls="--", zorder=6,
           label=r"$y^+ = 30$ (lower WF bound)")
ax.axhline(300, color="#e08214", lw=1.5, ls="--", zorder=6,
           label=r"$y^+ = 300$ (upper WF bound)")
ax.axhspan(30, 300, alpha=0.04, color="green",
           label="Valid wall-function range")

# y-limits: 0 to max of yp_max with padding
ax.set_ylim(0, smart_ylim(yp_max, pad_frac=0.25)[1])

# Annotate averages
for xi, ya in zip(x, yp_avg):
    ax.text(xi, ya + ax.get_ylim()[1] * 0.02,
            f"{ya:.1f}", ha="center", va="bottom",
            fontsize=8, color=col, fontweight="bold")

ax.legend(loc="upper right", fontsize=8, ncol=2)
save(fig, "yplus")

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 4 — Minimum Cp
# ══════════════════════════════════════════════════════════════════════════
print("Plotting Cp_min ...")

fig, ax = base_axes(
    r"Minimum Surface Pressure Coefficient $\overline{C}_{p,\mathrm{min}}$",
    r"Minimum $\overline{C}_p$ $[-]$")

col = COLS["Cp"]
ax.plot(x, Cp_min, color=col, marker="^", ms=8, zorder=4, lw=1.8,
        label=rf"{TEX} $\overline{{C}}_{{p,\mathrm{{min}}}}$")
ax.fill_between(x, Cp_min, max(Cp_min) + 0.01, alpha=0.08, color=col)

ax.axhline(WT_CP_MIN, color="darkorange", lw=1.5, ls="--", zorder=5,
           label=rf"WT $\overline{{C}}_{{p,\mathrm{{min}}}} = {WT_CP_MIN}$ (TPU)")

ymin, ymax = smart_ylim(Cp_min, pad_frac=0.55, ref_vals=[WT_CP_MIN])
ax.set_ylim(ymin, ymax)

annotate_vals(ax, x, Cp_min, fmt="{:.4f}", color=col)
pct_change_arrows(ax, x, Cp_min)

ax.legend(loc="lower right")
save(fig, "Cpmin")

# ══════════════════════════════════════════════════════════════════════════
# FIGURE 5 — Computation time
# ══════════════════════════════════════════════════════════════════════════
print("Plotting computation time ...")

time_min = time_s / 60.0
col      = COLS["time"]

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.set_title(
    r"Mesh Convergence: Computation Time"
    "\n"
    rf"{TEX} RANS,  $\theta=30^\circ$,  8 MPI cores",
    fontsize=11, pad=10)

bars = ax.bar(x, time_min, color=col, edgecolor="white",
              lw=0.5, zorder=3, alpha=0.82,
              label="Wall-clock time")

# Bar value labels: minutes and seconds
for xi, tm, ts in zip(x, time_min, time_s):
    ax.text(xi, tm + max(time_min) * 0.02,
            f"{int(tm)}m {int(ts % 60)}s",
            ha="center", va="bottom", fontsize=8.5,
            color=ANNOT, fontweight="bold")

# Secondary axis: relative cost
ax2 = ax.twinx()
speedup = time_s / time_s[0]
ax2.plot(x, speedup, color="#d6604d", marker="o", ms=7,
         lw=1.5, ls="--", zorder=5,
         label="Relative cost (Mesh 1 = 1$\\times$)")
ax2.set_ylabel(r"Relative computation cost $[-]$", color="#d6604d")
ax2.tick_params(axis="y", labelcolor="#d6604d")
ax2.set_ylim(0, max(speedup) * 1.3)

ax.set_xticks(x)
ax.set_xticklabels(MESH_LABELS, fontsize=8.5)
ax.set_xlabel("Mesh level (approximate cell count)")
ax.set_ylabel("Wall-clock time [min]")
ax.set_ylim(0, max(time_min) * 1.22)
ax.grid(True, axis="y", ls="--", alpha=0.35, zorder=0)

lines1, labs1 = ax.get_legend_handles_labels()
lines2, labs2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labs1 + labs2, loc="upper left", fontsize=8.5)

plt.tight_layout()
save(fig, "time")

# ══════════════════════════════════════════════════════════════════════════
# CSV summary
# ══════════════════════════════════════════════════════════════════════════
print("Writing CSV ...")

df = pd.DataFrame({
    "Model"               : MODEL_NAME,
    "Mesh_label"          : ["Mesh 1", "Mesh 2", "Mesh 3", "Mesh 4", "Mesh 5", "Mesh 6"],  # ← added Mesh 6
    "Cells_approx"        : MESH_CELLS,
    "Cd"                  : Cd,
    "Cl"                  : Cl,
    "yplus_min_TowerBody" : yp_min,
    "yplus_max_TowerBody" : yp_max,
    "yplus_avg_TowerBody" : yp_avg,
    "Cp_min"              : Cp_min,
    "WallClock_s"         : time_s,
    "WallClock_min"       : np.round(time_s / 60, 2),
})

csv_path = os.path.join(OUT_DIR, f"convergence_summary_{MODEL_NAME}.csv")
df.to_csv(csv_path, index=False)
print(f"  Saved: {csv_path}")

print("\nSummary:")
print(df.to_string(index=False))
print(f"\nAll outputs saved to: {OUT_DIR}")
