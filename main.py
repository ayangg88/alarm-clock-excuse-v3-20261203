from pathlib import Path


# The clock repays yesterday's smack by refusing to ring today.
ENTRY = "I rang yesterday. You hit me. Today I'm observing a minute of silence."


def main():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
