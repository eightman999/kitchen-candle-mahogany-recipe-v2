import os

TEXT = (
    "Inspired-by Mahogany Teakwood candle - an original blend from its public notes (rich mahogany, black teakwood, dark oak, frosted lavender), not the proprietary formula. You need: 200 g soy wax flakes, 16 g woody fragrance oil with a lavender top note (8% load), one 240 ml jar, one ECO-10 wick (6 mm). Melt the wax in a double boiler to 70 C, take it off the heat, stir in the oil for 2 minutes, cool to 55 C, then pour slowly around the centred wick. Rest 1 hour at room temperature, trim the wick to 5 mm, and cure 7 days before lighting. Safety: burn only on a heat-proof surface, away from drafts, and never leave it unattended."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
