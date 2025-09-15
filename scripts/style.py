# scripts/style.py
# Purpose: Load brand defaults and apply Matplotlib style uniformly (palette = your site colors).

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl
import yaml

ROOT = Path(__file__).resolve().parents[1]
CFG  = ROOT / "config" / "defaults.yaml"
MPL  = ROOT / "config" / "style.mplstyle"

def load_config():
    with open(CFG, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def _hex_to_rgb(hex_str: str):
    s = hex_str.lstrip("#")
    return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))

def _rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)

def _mix(c1, c2, t: float):
    """Linear blend of two RGB tuples; t in [0,1]."""
    return tuple(int((1 - t) * c1[i] + t * c2[i]) for i in range(3))

def _tints_from(hex_color: str):
    """Generate pleasant tints of the primary for multi-series charts."""
    base = _hex_to_rgb(hex_color)
    white = (255, 255, 255)
    return [
        _rgb_to_hex(base),                # 100%
        _rgb_to_hex(_mix(base, white, .20)),
        _rgb_to_hex(_mix(base, white, .40)),
        _rgb_to_hex(_mix(base, white, .60)),
    ]

def apply_style():
    """
    Apply shared Matplotlib style and set:
      - color cycle from your brand blue + neutrals
      - background/text colors
      - optional beige paper-like background (to echo your site) if enabled
    """
    cfg = load_config()
    plt.style.use(MPL.as_posix())

    colors = cfg.get("colors", {})
    primary = colors.get("primary", "#004CFF")
    cycle = _tints_from(primary) + [
        colors.get("neutral_1", "#1F2937"),
        colors.get("neutral_2", "#6B7280"),
        colors.get("neutral_3", "#A3AAB2"),
    ]
    mpl.rcParams["axes.prop_cycle"] = mpl.cycler(color=cycle)

    # Background & text
    bg = colors.get("background", "#FFFFFF")
    fg = colors.get("text", "#0B0F19")

    # Optional beige background (kept off by default for readability)
    if str(cfg.get("chart_background", "white")).lower() == "beige":
        # pick a very light beige from your overlay
        bg = colors.get("beige_3", "#FDF2E9")

    mpl.rcParams["figure.facecolor"]  = bg
    mpl.rcParams["axes.facecolor"]    = bg
    mpl.rcParams["savefig.facecolor"] = bg
    mpl.rcParams["text.color"]        = fg
    mpl.rcParams["axes.labelcolor"]   = fg
    mpl.rcParams["xtick.color"]       = fg
    mpl.rcParams["ytick.color"]       = fg

    return cfg
