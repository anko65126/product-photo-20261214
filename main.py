"""Entry: a reusable product-photo prompt formula with one filled example."""

FORMULA = """FORMULA (fill brackets):
"Studio photo of [PRODUCT], three-quarter view, eye level, centered on seamless [warm off-white] backdrop, soft key light upper-left, fill right, one soft shadow lower-right, on [matte stone plinth], true color, focus on [HERO DETAIL], shallow depth of field, headline space above, photorealistic, 4:5, no people, hands, text or props."
One light, one shadow, one surface.
EXAMPLE: "Studio photo of a brushed-steel pour-over kettle, three-quarter view, eye level, centered on seamless warm off-white backdrop, soft key light upper-left, fill right, one soft shadow lower-right, on matte stone plinth, true color, focus on the gooseneck spout, shallow depth of field, headline space above, photorealistic, 4:5, no people, hands, text or props."
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
