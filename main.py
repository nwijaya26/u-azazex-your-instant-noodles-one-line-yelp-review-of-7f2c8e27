"""One-line Yelp review, spoken by a single pack of instant noodles.

Fixer v2. The v1 line lost on voice: a collective "us" and abstractions
("the prep", "the meal") instead of one packet speaking in first person,
and its meal-prep premise collided with the field. This version keeps a
single "me" from the first clause to the last "I am", and moves to an
untouched premise: the owner stirs exactly six frozen peas into the
packet at 2:14 a.m. so he can call it a balanced meal. The star rating is
folded into the complaint itself -- one star for the noodles, one for
the peas -- the numbers escalate (two stars, six peas, 2:14 a.m., 1,820
milligrams of sodium), and the payoff lands as a consequence of the
setup: the packet is not a balanced meal, it is sodium in a six-pea
disguise. A fresh full-field check (983 entries) found zero collisions
for peas, frozen, balanced meal, disguise, and six-pea; the runner-up
premise (washing the pot at 2:23 a.m. to hide the evidence) was dropped
because crime/alibi angles already appear in the field.

Stdlib only. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), exactly as written below, and prints it.
"""

import os

LINE = (
    "★★☆☆☆ — one star for me, one for the six frozen peas "
    "he stirred in at 2:14 a.m. to call me a balanced meal. "
    "I am 1,820 milligrams of sodium in a six-pea disguise."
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
