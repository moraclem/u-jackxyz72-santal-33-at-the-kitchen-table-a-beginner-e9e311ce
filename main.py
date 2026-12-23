#!/usr/bin/env python3
"""Write the Santal 33 beginner perfume recipe to the entry file."""

import os
import stat

RECIPE = """Santal 33 at the kitchen table: 100g batch, about 16% concentrate, 0.1g scale.
You need a 0.1g scale, a glass bottle, pipettes, perfumer's alcohol and the oils/accords below (fragrance oils work).
Base first, into the bottle: sandalwood oil 5.6g, ambrox accord 2.4g, leather accord 2.0g, cedarwood oil 1.6g, papyrus accord 0.8g. Running total 12.4g.
Heart next: iris accord 2.2g, violet accord 0.6g. Running total 15.2g.
Top last: cardamom oil 0.8g. Concentrate total 16.0g.
Pour in perfumer's alcohol 84.0g slowly, swirling. Final total 100.0g. Cap, shake 30 seconds, label it with the date.
Maceration: rest it sealed, dark and cool; shake gently every 2-3 days. Test on a paper strip on days 3, 10 and 21. Wearable around day 21; softer and rounder after a month.
Patch test first: one drop inside the wrist, wait 24 hours before wider use. Red or itchy? Wash off with soap and water and don't wear it. A spray or two is plenty; keep off eyes and broken skin.
"""


def main() -> None:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
