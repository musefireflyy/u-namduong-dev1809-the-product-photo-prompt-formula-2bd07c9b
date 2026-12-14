import os
from pathlib import Path

# One reusable formula: swap only [PRODUCT] and [COLOR/MATERIAL];
# every photographic decision is already locked in a named slot.
FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT] in [COLOR/MATERIAL], "
    "centered, square crop, 80% of frame, on [SURFACE: stone plinth] "
    "against [BACKGROUND: seamless warm-white sweep], "
    "[ANGLE: 30-degree three-quarter, eye-level], "
    "[LENS: 85mm, f/8, tack-sharp], "
    "[LIGHT: softbox 45 degrees left, white bounce right, soft shadow beneath], "
    "[STYLE: premium minimal, true color, crisp label, "
    "no props, hands, text, or watermark]."
)

# The same slots, resolved for one specific small product.
EXAMPLE = (
    "EXAMPLE: Studio photo of a scented candle in amber glass, centered, "
    "square crop, 80% of frame, on a stone plinth against a seamless "
    "warm-white sweep, 30-degree three-quarter, eye-level, 85mm, f/8, "
    "tack-sharp, softbox 45 degrees left, white bounce right, soft shadow "
    "beneath, premium minimal, true color, crisp label, no props, hands, "
    "text, or watermark."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
