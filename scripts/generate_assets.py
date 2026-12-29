"""Regenerate the repository banner and workflow artwork with matplotlib."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

try:
    sys.path.insert(0, str(Path(sys.executable).parent.parent.parent))
    from daimon_runtime import setup_plot

    setup_plot()
except ImportError:
    pass

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.sans-serif"] = [
    "Microsoft YaHei",
    "SimHei",
    "Noto Sans CJK SC",
    "DejaVu Sans",
]
plt.rcParams["axes.unicode_minus"] = False

BG = "#0B1020"
PANEL = "#151D34"
PURPLE = "#8B7CFF"
TEAL = "#53E0C1"
TEXT = "#F5F7FF"
MUTED = "#AAB4D0"


def canvas(width: int, height: int):
    fig = plt.figure(figsize=(width / 100, height / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    return fig, ax


def rounded(ax, x, y, width, height, color=PANEL, edge="#293556", radius=24, lw=1.4):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle=f"round,pad=0.02,rounding_size={radius}",
        facecolor=color,
        edgecolor=edge,
        linewidth=lw,
    )
    ax.add_patch(patch)
    return patch


def banner() -> None:
    fig, ax = canvas(1600, 500)
    for x, y, radius, color, alpha in [
        (1410, 410, 190, PURPLE, 0.13),
        (1240, 70, 160, TEAL, 0.08),
        (150, 480, 150, PURPLE, 0.06),
    ]:
        ax.add_patch(Circle((x, y), radius, facecolor=color, edgecolor="none", alpha=alpha))

    ax.text(100, 355, "CO-CREATE", fontsize=28, color=TEAL, weight="bold", family="sans-serif")
    ax.text(95, 245, "PromptPartner", fontsize=58, color=TEXT, weight="bold", family="sans-serif")
    ax.text(100, 155, "From a rough idea to a clear, actionable prompt", fontsize=22, color=TEXT)
    ax.text(100, 92, "CLARIFY  ·  COLLABORATE  ·  ITERATE", fontsize=17, color=MUTED, family="sans-serif")

    rounded(ax, 1000, 278, 450, 105, color="#18233E", edge="#3B4D78")
    ax.text(1040, 333, "“I have a rough idea...”", fontsize=24, color=MUTED)
    rounded(ax, 900, 95, 600, 130, color="#25204A", edge=PURPLE)
    ax.text(
        1200,
        160,
        "Clear goals · Confirmed boundaries\nIterative refinement",
        fontsize=19,
        color=TEXT,
        ha="center",
        va="center",
        linespacing=1.5,
    )
    ax.add_patch(FancyArrowPatch((1210, 270), (1210, 235), arrowstyle="-|>", mutation_scale=24, color=TEAL, lw=2))
    fig.savefig(ASSETS / "banner.png", bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)


def workflow() -> None:
    fig, ax = canvas(1600, 610)
    ax.text(800, 540, "The collaborative prompt refinement workflow", fontsize=34, color=TEXT, weight="bold", ha="center")
    ax.text(800, 490, "Adaptive questioning instead of a fixed questionnaire", fontsize=20, color=MUTED, ha="center")

    steps = [
        ("01", "Rough idea", "One sentence is enough"),
        ("02", "Assess completeness", "Find key ambiguity"),
        ("03", "Clarify progressively", "Broad to specific"),
        ("04", "Formal prompt", "Role and requirements"),
        ("05", "Select and iterate", "Merge after approval"),
    ]
    xs = [55, 365, 675, 985, 1295]
    for index, (number, title, subtitle) in enumerate(steps):
        x = xs[index]
        rounded(ax, x, 225, 250, 175, color="#151F38", edge="#33436B", radius=22)
        ax.text(x + 25, 352, number, fontsize=17, color=TEAL, weight="bold")
        ax.text(x + 20, 296, title, fontsize=15, color=TEXT, weight="bold")
        ax.text(x + 20, 250, subtitle, fontsize=13, color=MUTED)
        if index < len(steps) - 1:
            ax.add_patch(FancyArrowPatch((x + 255, 312), (xs[index + 1] - 10, 312), arrowstyle="-|>", mutation_scale=20, color=PURPLE, lw=2))

    rounded(ax, 180, 65, 1240, 88, color="#111A2E", edge="#293B61", radius=20)
    ax.text(800, 110, "Users decide requirements · AI offers suggestions · No unapproved additions", fontsize=20, color=TEXT, ha="center")
    fig.savefig(ASSETS / "workflow.png", bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    banner()
    workflow()
    print(f"Generated artwork in {ASSETS}")
