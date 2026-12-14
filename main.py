#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes one reusable AI image prompt formula to /output/entry.txt:
a fill-in template with every photographic decision locked as a slot,
plus one filled example on a specific small product.
"""

import os

ENTRY = (
    "Fill in the brackets \u2014 swap only [PRODUCT] and [MATERIAL + COLOUR]; "
    "every other slot stays fixed.\n"
    "\n"
    "TEMPLATE \u2014 Studio photo of [PRODUCT], [MATERIAL + COLOUR], centred on "
    "[BACKGROUND], [LIGHTING], shot [CAMERA ANGLE] with [LENS], [STYLE], "
    "soft shadow, 4:5, photorealistic, no text, no hands.\n"
    "\n"
    "EXAMPLE \u2014 Studio photo of a matte sage-green ceramic mug, centred on a "
    "seamless warm-white backdrop, soft diffused window light from the left "
    "with a gentle fill, shot straight-on at eye level with an 85mm lens, "
    "clean minimal e-commerce style, soft shadow, 4:5, photorealistic, "
    "no text, no hands."
)


def main() -> None:
    # Self-check against the scorer gate: UTF-8 text, 1-780 characters,
    # under 120 words in total (template + filled example).
    body = ENTRY.strip()
    assert 1 <= len(body) <= 780, f"entry is {len(body)} chars, gate is 1-780"
    assert len(body.split()) < 120, f"entry is {len(body.split())} words, cap is 120"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(body + "\n")
    print(f"wrote {path}: {len(body)} chars, {len(body.split())} words")


if __name__ == "__main__":
    main()
