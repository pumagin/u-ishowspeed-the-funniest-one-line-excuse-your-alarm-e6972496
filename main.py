from pathlib import Path

LINE = (
    "I did scream at 7:00; you hurled me into the laundry basket, "
    "where I spent your 8:30 meeting face-down in yesterday's gym "
    "socks, filing for divorce from your nightstand."
)


def main() -> None:
    output_dir = Path("/output")
    if not output_dir.exists():
        output_dir = Path("out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
