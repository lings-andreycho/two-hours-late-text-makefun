"""Two Hours Late, One Perfect Excuse: a short text to the boss."""

from pathlib import Path

MESSAGE = (
    "Boss, my alarm clock unionized overnight, my pillow took me hostage, "
    "and I am negotiating my release \u2014 there in 20, coffee in hand."
)


def main():
    words = MESSAGE.split()
    assert len(words) < 25, len(words)
    assert 1 <= len(MESSAGE) <= 180, len(MESSAGE)
    target = Path("/output/entry.txt")
    if not target.parent.is_dir():
        target = Path("entry.txt")
    target.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()
