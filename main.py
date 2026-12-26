#!/usr/bin/env python3
"""Kitchen perfumery entry: inspired-by Black Opium recipe.

Writes one short recipe (1000 characters or fewer) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

RECIPE = (
    "Midnight Roast, a 30g inspired-by batch. Weigh into a clean glass vial: "
    "coffee absolute 1.8g, vanilla oleoresin 1.5g, jasmine absolute 0.45g, "
    "orange blossom absolute 0.3g, pear accord 0.15g, pink pepper oil 0.12g, "
    "patchouli oil 0.36g, cedarwood oil 0.32g, perfumer's alcohol 25g "
    "(5g concentrate, about 17%, a wearable eau de parfum strength). "
    "Coffee outweighs vanilla on purpose: the opening stays dark and bitter "
    "like unsweetened espresso, vanilla only rounding the edges, never a "
    "sweet cafe drink. Blend patchouli, cedar, vanilla and coffee first; "
    "then jasmine, orange blossom, pear and pink pepper so the bright notes "
    "stay lifted; add alcohol last. Cap, shake 30 seconds, macerate cool "
    "and dark 3 weeks (shake daily week one), then cure undisturbed 1 week. "
    "Chill overnight and filter through a coffee filter into a spray bottle. "
    "Patch-test one drop on the inner elbow, wait 24 hours, and stop if it "
    "itches or reddens; keep from eyes and flame, never wear oils undiluted."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of range"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
