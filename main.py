#!/usr/bin/env python3
"""Ruby Amber at Home — writes the bounty entry text to /output/entry.txt."""

import os

ENTRY = (
    "Ruby Amber at Home (original inspired-by, not the commercial formula). "
    "Makes 20 g, 20% w/w; buy from a perfumery supplier, weigh to 0.01 g. "
    "Concentrate 4.00 g: ambroxan 1.10, Iso E Super (amberwood) 0.90, "
    "Hedione (jasmine lift) 0.55, ethyl maltol (sugar-cane sweetness) 0.45, "
    "10% saffron tincture 0.25, 10% jasmine absolute 0.20, fir balsam absolute 0.20, "
    "cedarwood oil 0.20, ambergris substitute 0.10, 10% oakmoss absolute 0.05. "
    "Warm 8 g perfumer's alcohol in a water bath; dissolve ethyl maltol, then ambroxan. "
    "Add base (fir, cedar, oakmoss, ambergris), heart (Iso E, Hedione), top last "
    "(saffron, jasmine), swirling each time. Seal dark 7 days, add 8 g alcohol "
    "(16 g total), macerate 21-28 days cool/dark, shaking daily week 1. "
    "Chill 24 h, filter if cloudy, rest 48 h. Settled when saffron sparkles over "
    "warm amber, not raw alcohol. Wear 2 sprays on pulse points; store upright "
    "cool/dark. Flammable: patch-test, avoid eyes/broken skin, obey supplier "
    "IFRA/SDS limits (oakmoss especially)."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"recipe card out of bounds: {len(ENTRY)} chars, kettle refuses to pour")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
