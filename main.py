"""Write the pillow's alibi: a single line to /output/entry.txt."""

from pathlib import Path

# Interrogation-room pillow: it only ever holds heads. The snooze
# button is the accomplice that kept renewing the sentence.
ALIBI = (
    "Officer, I don't kidnap, I only hold heads \u2014 blame your "
    "snooze button, it kept extending my custody nine minutes at a time."
)


def main() -> None:
    assert 1 <= len(ALIBI) <= 160
    assert "\n" not in ALIBI
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ALIBI, encoding="utf-8")


if __name__ == "__main__":
    main()
