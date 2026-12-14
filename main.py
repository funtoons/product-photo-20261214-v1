"""Write the product-photo prompt formula entry to /output/entry.txt.

The formula locks every photographic decision as a labeled slot (angle,
lens, background, lighting, style) with a preset value, so a seller only
swaps the product and background color. The filled example mirrors the
formula slot for slot on a matte crimson lipstick tube.
"""

import os

ENTRY = (
    "Swap only [PRODUCT] and [COLOR]: Studio e-commerce photo of [PRODUCT], "
    "centered filling 80% of square frame, [ANGLE: 45-degree three-quarter, eye level], "
    "[LENS: 85mm, f/8, label tack-sharp], on [BACKGROUND: seamless COLOR sweep], "
    "[LIGHTING: big softbox upper-left, white fill right, rim light behind], "
    "[STYLE: clean premium catalog, photorealistic, true color], "
    "soft contact shadow, no hands/props/text/distortion. "
    "Example: Studio e-commerce photo of matte crimson lipstick tube, "
    "centered filling 80% of square frame, 45-degree three-quarter, eye level, "
    "85mm, f/8, label tack-sharp, on seamless white sweep, "
    "big softbox upper-left, white fill right, rim light behind, "
    "clean premium catalog style, photorealistic, true color, "
    "soft contact shadow, no hands/props/text/distortion."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
