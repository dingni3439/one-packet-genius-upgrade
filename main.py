"""Write the instant-noodle upgrade sentence to entry.txt."""

import os

LINE = (
    "Stir in a spoonful of chili crisp with a splash of hot noodle water, "
    "and the broth turns glossy and fiery, clinging to every strand."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
