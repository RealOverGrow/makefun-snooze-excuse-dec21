import os

LINE = (
    "Five more minutes, alarm: for the 147th morning, last-night me "
    "set you for 6:00 like he pays rent here, so I'm firing him "
    "and rehiring him at 6:05."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
