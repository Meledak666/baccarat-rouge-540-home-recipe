#!/usr/bin/env python3
"""Baccarat Rouge 540 inspired-by home recipe entry.

Writes the recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, stdlib only, no network.
"""
import os
import sys

RECIPE = """BR540-inspired home recipe: 10 ml EDP, 20% concentrate. An original inspired-by blend from the public notes (saffron, jasmine / amberwood, ambergris / fir balsam, cedar, sugar cane, ambroxan, oakmoss), not the commercial formula.
Concentrate 2.00 ml: ambroxan 10% in DPG (ambergris) 0.60 ml; ethyl maltol 10% in DPG (sugar cane) 0.50 ml; Iso E Super (amberwood) 0.40 ml; hedione (jasmine) 0.20 ml; saffron tincture 10% 0.10 ml; cedarwood oil 0.08 ml; fir balsam absolute 10% 0.06 ml; labdanum absolute 10% 0.04 ml; oakmoss absolute 10% 0.02 ml. Total 2.00 ml.
Method: warm the ambroxan and ethyl maltol dilutions until clear; add balsam, labdanum, oakmoss, cedar, then Iso E Super, hedione, saffron last. Top up with perfumer's alcohol 8.00 ml to 10.00 ml. Dilutions are sold ready-made; measure with a 1 ml pipette.
Macerate 2 weeks dark and cool, shake daily. Settled when the sugar reads smooth, not sharp, and saffron no longer stands apart. Patch test; wear 2 sprays; store away from sunlight."""


def main() -> int:
    text = RECIPE.strip()
    if not (1 <= len(text) <= 1000):
        print(f"gate fail: {len(text)} chars", file=sys.stderr)
        return 1
    if any(ord(c) < 32 and c != "\n" for c in text):
        print("gate fail: control character", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
