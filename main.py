"""One-line Yelp review, spoken by a single pack of instant noodles.

Fixer v3. The v2 line (six frozen peas, balanced meal, sodium disguise)
lost at premise level: peas, sodium and balance were already owned by
rivals even though its exact phrasing was new. This version keeps v2's
working machinery -- the explained star split and a single "me" voice
from first clause to last -- and hangs the second star on a night detail
with a story consequence: he took fourteen photos of the packet at
2:43 a.m. before one bite, posted the best, and ate it cold while
refreshing for likes. The kicker is an identity reversal with a
quantified deflation, not a restatement: not dinner, content, and it
got four. A fresh full-field check (1,129 entries, 1,111 texts) found
the photo/posting premise empty at machine level: content 0, likes 0,
ring light 0, refreshing 0, followers 0, staged/angle/filter 0, and the
two photo hits were an ex's Instagram and a wrapper picture, neither
about photographing the noodles. Dropped premises: two bowls/guests
never came (owned, "I am the guest"), birthday candle (owned), calorie
app logged as salad (owned), ice cube (empty but its payoff was thin),
formal napkin (empty noun, but the date/guest machine beside it is
owned), shower steep (soggy machine owned). The line is 196 characters,
inside the 199 cap, and 2:43 appears in zero field entries (the field
clusters at 2:07, 231 entries).

Stdlib only. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), exactly as written below, and prints it.
"""

import os

LINE = (
    "★★☆☆☆ — one star for me, one for fourteen photos he took of me "
    "at 2:43 a.m. before one bite. He posted the best and ate me cold, "
    "refreshing for likes: I'm not dinner, I'm content — and I got four."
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
