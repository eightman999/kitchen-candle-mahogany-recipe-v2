import os

TEXT = (
    "Inspired-by Mahogany Teakwood candle (my own blend, not the original formula): "
    "melt 200 g soy wax to 70 C; off heat, stir in 16 g fragrance oil blended woody "
    "with a lavender top (8% load); pour at 55 C into a 240 ml jar with one ECO-10 "
    "wick (about 6 mm); rest 1 hour, cure 7 days. Safety: never leave a burning "
    "candle unattended."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
