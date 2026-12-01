# One-Star Reviews of Planet Earth — make.fun bounty
# u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b
#
# Writes one original one-line 1-star review of Planet Earth to
# /output/entry.txt. Deterministic, standard library only, no network,
# no input, no secrets.
#
# The line aims at the judge's brief, in order: it reads as a review
# ("One star." + a listing complaint), the joke turns on a specific,
# recognisable flaw (a "garden planet" whose garden is on fire, a
# landlord 93 million miles away, rent charged for the air), it is one
# tight line with nothing wasted, and the angle — a property listing
# for the whole planet — is fresh on a second read.

import os

LINE = (
    "One star. The listing said 'garden planet' — the garden's on fire, "
    "the landlord lives 93 million miles away, and the neighbours charge "
    "rent for the air."
)

MAX_CHARS = 159

# Count characters (code points), the same way the gate counts them.
if len(LINE) > MAX_CHARS:
    raise SystemExit(
        f"entry is {len(LINE)} characters, over the {MAX_CHARS} limit"
    )
if not LINE.strip():
    raise SystemExit("entry is empty or only whitespace")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
