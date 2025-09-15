# scripts/plot_utils.py
# Purpose: Chart builders with consistent styling and branded footer.

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from .style import apply_style

def add_footer(fig, left_text: str, right_text: str, alpha: float = 0.9):
    """Footer with source (left) and handle (right)."""
    fig.text(0.01, 0.01, left_text, ha="left",  va="bottom", alpha=alpha)
    fig.text(0.99, 0.01, right_text, ha="right", va="bottom", alpha=alpha)

def line_chart(df: pd.DataFrame, x: str, y: str, title: str,
               footer_left: str, footer_right: str, outfile: Path):
    cfg = apply_style()
    fig, ax = plt.subplots()
    ax.plot(df[x], df[y], marker="o")
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    add_footer(fig, footer_left or cfg["figure"]["footer_left"],
               footer_right or cfg["figure"]["footer_right"],
               alpha=cfg["figure"]["watermark_alpha"])
    outfile.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(outfile.as_posix()); plt.close(fig)

def bar_chart(df: pd.DataFrame, x: str, y: str, title: str,
              footer_left: str, footer_right: str, outfile: Path, horizontal: bool = False):
    cfg = apply_style()
    fig, ax = plt.subplots()
    (ax.barh(df[x], df[y]) if horizontal else ax.bar(df[x], df[y]))
    ax.set_title(title)
    ax.set_xlabel(x if not horizontal else y)
    ax.set_ylabel(y if not horizontal else x)
    add_footer(fig, footer_left or cfg["figure"]["footer_left"],
               footer_right or cfg["figure"]["footer_right"],
               alpha=cfg["figure"]["watermark_alpha"])
    outfile.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(outfile.as_posix()); plt.close(fig)
