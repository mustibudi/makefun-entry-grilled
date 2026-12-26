"""Entry program: writes the one-line recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Mayo two sourdough slices, sandwich 60g grated aged cheddar and 40g "
    "mozzarella over Dijon, dust outsides with parmesan, griddle low under "
    "a lid 4 minutes a side, rest 1 minute, cut diagonally."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
