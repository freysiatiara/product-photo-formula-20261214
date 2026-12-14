#!/usr/bin/env python3
"""The Product Photo Prompt Formula — make.fun entry generator.

Writes one reusable AI image prompt formula (locked photography slots,
only product/color/surface swap) plus one filled example to
/output/entry.txt. Override the destination with ENTRY_OUTPUT.
"""

import os
import sys

TEXT = """FORMULA — swap [product]/[color]/[surface] only:
Studio e-commerce photo of [product] in [color] on [surface], centered. Lighting: soft diffused key upper-left, gentle fill. Background: seamless warm-white sweep, soft shadow. Camera: eye-level 3/4 angle, 85mm, f/8, all sharp. Style: premium catalog, true color, crisp label, negative space. No hands, text, watermark, distortion.

EXAMPLE: Studio e-commerce photo of a small glass serum dropper bottle in deep amber on a beige stone slab, centered. Lighting: soft diffused key upper-left, gentle fill. Background: seamless warm-white sweep, soft shadow. Camera: eye-level 3/4 angle, 85mm, f/8, all sharp. Style: premium catalog, true color, crisp label, negative space. No hands, text, watermark, distortion."""


def main():
    if len(TEXT) > 780:
        sys.exit("entry text exceeds 780 characters: %d" % len(TEXT))
    if len(TEXT.split()) >= 120:
        sys.exit("entry text must stay under 120 words: %d" % len(TEXT.split()))

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
