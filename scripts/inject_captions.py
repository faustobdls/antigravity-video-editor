#!/usr/bin/env python3
"""
inject_captions.py — Injeta blocos de legenda (captions_groups.json) no HTML do HyperFrames.

Substitui o marcador <!-- CAPTIONS_SLOT --> por elementos .clip com timing exato
e destaque opcional na última palavra ou palavra-chave de cada bloco.
"""

import argparse
import html
import json
import sys
from pathlib import Path


def build_caption_html(groups: list[dict], highlight_last: bool = True) -> str:
    blocks = []
    for g in groups:
        cid = f"cap-{g['id']:04d}"
        start = round(float(g["start"]), 3)
        dur = max(0.15, round(float(g["duration"]), 3))
        words = [w["word"] for w in g.get("words", [])] or g["text"].split()

        if highlight_last and len(words) >= 2:
            body = " ".join(html.escape(w) for w in words[:-1]) + f' <span class="hl">{html.escape(words[-1])}</span>'
        else:
            body = html.escape(" ".join(words))

        blocks.append(
            f'      <div id="{cid}" class="clip" data-start="{start}" data-duration="{dur}">'
            f'<div class="caption-pill">{body}</div></div>'
        )
    return "\n".join(blocks)


def main() -> None:
    parser = argparse.ArgumentParser(description="Injeta legendas do captions_groups.json em um index.html HyperFrames.")
    parser.add_argument("--captions", "-c", required=True, help="Caminho para captions_groups.json")
    parser.add_argument("--html", "-f", required=True, help="Caminho para index.html do projeto HyperFrames")
    parser.add_argument("--no-highlight", action="store_true", help="Remove destaque colorido na palavra final")
    args = parser.parse_args()

    cap_path = Path(args.captions).expanduser().resolve()
    html_path = Path(args.html).expanduser().resolve()

    groups = json.loads(cap_path.read_text(encoding="utf-8"))
    content = html_path.read_text(encoding="utf-8")

    marker = "<!-- CAPTIONS_SLOT -->"
    if marker not in content:
        print(f"Erro: marcador '{marker}' não encontrado em {html_path}", file=sys.stderr)
        sys.exit(1)

    rendered = build_caption_html(groups, highlight_last=not args.no_highlight)
    updated = content.replace(marker, f"{marker}\n{rendered}")
    html_path.write_text(updated, encoding="utf-8")
    print(f"✅ {len(groups)} blocos de legenda injetados em {html_path}")


if __name__ == "__main__":
    main()
