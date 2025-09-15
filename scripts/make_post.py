# scripts/make_post.py
# Purpose: From a CSV, generate a chart PNG and a LinkedIn-ready post draft (Markdown).

import argparse
from pathlib import Path
import pandas as pd
from jinja2 import Template
from .plot_utils import line_chart, bar_chart
from .style import load_config, ROOT

def render_post(template_path, out_path, **kwargs):
    tpl = Path(template_path).read_text(encoding="utf-8")
    out = Template(tpl).render(**kwargs)
    Path(out_path).write_text(out, encoding="utf-8")

def main():
    ap = argparse.ArgumentParser(description="Generate a branded chart and LinkedIn post.")
    ap.add_argument("--input", required=True)
    ap.add_argument("--x", required=True)
    ap.add_argument("--y", required=True)
    ap.add_argument("--chart", choices=["line","bar","barh"], default="line")
    ap.add_argument("--title", required=True)
    ap.add_argument("--takeaway", required=True)
    ap.add_argument("--insight", required=True)
    ap.add_argument("--data-note", default="")
    ap.add_argument("--method", default="")
    ap.add_argument("--output-img", default=str(ROOT / "figures" / "output.png"))
    ap.add_argument("--output-post", default=str(ROOT / "posts" / "post.md"))
    ap.add_argument("--source", default=None)
    ap.add_argument("--handle", default=None)
    args = ap.parse_args()

    cfg = load_config()
    df  = pd.read_csv(args.input)

    source = args.source or cfg["branding"]["source"]
    handle = args.handle or cfg["branding"]["handle"]
    footer_left  = f"Source: {source}"
    footer_right = f"@{handle}"

    out_img  = Path(args.output_img)
    out_post = Path(args.output_post)

    if args.chart == "line":
        line_chart(df, args.x, args.y, args.title, footer_left, footer_right, out_img)
    elif args.chart == "bar":
        bar_chart(df, args.x, args.y, args.title, footer_left, footer_right, out_img, horizontal=False)
    else:
        bar_chart(df, args.x, args.y, args.title, footer_left, footer_right, out_img, horizontal=True)

    tpl_path = ROOT / "templates" / "post.md.j2"
    render_post(
        tpl_path,
        out_post,
        title=args.title,
        takeaway=args.takeaway,
        insight=args.insight,
        data_note=(args.data_note or "see figure footer"),
        method=(args.method or "see README"),
        cta=cfg["post"]["cta"],
        hashtags=cfg["post"]["hashtags"],
    )

    print(f"✓ Image saved: {out_img}")
    print(f"✓ Post saved:  {out_post}")

if __name__ == "__main__":
    main()
