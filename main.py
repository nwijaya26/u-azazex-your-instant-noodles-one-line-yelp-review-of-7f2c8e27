"""One-line Yelp review, spoken by a single pack of instant noodles.

The joke's engine is a bulk-buy lie collapsing on a schedule. The narrator
knows exactly which packet it is -- number 19 of 24 -- because a packet
inside a multipack would. The owner bought the box on Sunday and called it
"meal prep"; by Thursday at 2:38 a.m. the prep is exposed as nothing but
the purchase itself, and the meal as panic with a barcode. The star rating
opens the line the way a Yelp review opens, the numbers escalate
(19 of 24, Sunday to Thursday, 2:38 a.m.), and the payoff arrives as a
consequence of the setup rather than a second, unrelated gag: if the prep
was only buying, the meal was never planned at all.

Stdlib only. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), exactly as written below, and prints it.
"""

import os

LINE = (
    "★★☆☆☆ Packet 19 of 24, boiled Thursday 2:38 a.m. "
    'You bought us Sunday and called it "meal prep." '
    "The prep was buying us. The meal is panic with a barcode."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
