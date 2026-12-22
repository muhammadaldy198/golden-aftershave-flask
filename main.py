# SPDX-License-Identifier: MIT
import os

# Golden Aftershave Balm: scented aftershave class. One 50g pump
# bottle: 35g aloe + 10g witch hazel + 3.5g glycerin + 1.5g scent.
RECIPE = (
    "Golden Aftershave Balm, a J'adore-inspired scented aftershave "
    "for one 50g pump bottle: whisk 35g aloe vera gel, 10g witch "
    "hazel and 3.5g glycerin in a clean bowl, then fold in 1.5g "
    "fragrance oils (3%, 30 drops) base first: musk 3, vanilla 3, "
    "cedar 1, blackberry 1; then heart: jasmine 3, "
    "lily-of-the-valley 1, tuberose 1, freesia 1, rose 3, orchid "
    "1, plum 1, violet 1; then top last: pear 3, melon 1, magnolia "
    "1, peach 1, mandarin 1, bergamot 1. Stir slowly 2 minutes, "
    "funnel into the bottle. Seal cool and dark 7 days, shaking "
    "daily; sniff-test day 3, stir in 1 drop jasmine if the heart "
    "feels shy. Smooth 2 pumps over freshly shaved skin and dab "
    "wrists: cool pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar lingers 4-6 hours. Patch test a dab on "
    "your inner forearm, wait 24 hours, skip broken skin, wash off "
    "if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
