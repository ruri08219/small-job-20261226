"""Write the entry text for the make.fun bounty to /output/entry.txt."""

import os

ENTRY = """TILL & TWINE sells receipt scanners to market stalls that still write prices on cardboard.
JOB: Turn this receipt into a table with a total for the day book. Prices are per item: 2 lemons at 0.40, 1 ball of twine at 1.25, 3 jars at 0.90.
WORK:
lemons | 2 | 0.40
twine | 1 | 1.25
jars | 3 | 0.90
total | | 2.55
LEAD, 5/10: "You added the price tags, not the basket. Multiply by quantity."
WORK AGAIN:
lemons | 2 x 0.40 | 0.80
twine | 1 x 1.25 | 1.25
jars | 3 x 0.90 | 2.70
total | | 4.75
LEAD, 9/10: "Hired. Count the basket, not the tags."
"""


def main():
    # The gate caps the entry at 1000 characters including the final
    # newline; fail loudly here rather than write an unjudged entry.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
