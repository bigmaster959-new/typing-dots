"""Write the one-line entry for the typing-dots bounty."""

from pathlib import Path

LINE = (
    "Your three dots blinked, vanished, blinked again, then nothing — "
    "so your chipped blue mug still waits by my sink."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    destination.chmod(0o644)


if __name__ == "__main__":
    main()
