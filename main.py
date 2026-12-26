from pathlib import Path

ENTRY = (
    "Mayo two sourdough slices, sandwich 60g grated aged cheddar and 40g "
    "mozzarella over Dijon, dust outsides with parmesan, griddle low under "
    "a lid 4 minutes a side, rest 1 minute, cut diagonally."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
