#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the output directory."""

import os

TEXT = """Black Opium-inspired kitchen perfume, 30 g batch (~15% scent)
Weigh on a 0.1 g scale into a clean glass spray bottle:
Vanilla absolute 1.20 g; coffee absolute 0.90 g; jasmine absolute 0.60 g; orange blossom absolute 0.45 g; pear accord 0.45 g; patchouli oil 0.30 g; cedarwood oil 0.30 g; pink pepper oil 0.15 g; perfumer's alcohol 25.65 g.
1) Warm thick absolutes, bottles closed, in warm water 5 min. Add vanilla, patchouli and cedar first, then coffee, jasmine and orange blossom, last pear and pink pepper. 2) Pour in alcohol, cap, shake 1 min until clear. Label with date. 3) Macerate in a cool dark cupboard 3 weeks, shaking daily week one, then rest 48 hours; coffee-vanilla deepens as the sharp top softens.
Patch test: one spray inside the elbow, wait 24 hours; do not use if red, itchy or sore. Keep away from flame, eyes, broken skin and children; never ingest. Coffee-vanilla leads, white flowers glow, pear and pink pepper sparkle, patchouli-cedar grounds it.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
