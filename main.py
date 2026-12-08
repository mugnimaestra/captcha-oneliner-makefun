from pathlib import Path

LINE = (
    "For your security, please verify you are human again; "
    "I did not care for the tone of your first click."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
