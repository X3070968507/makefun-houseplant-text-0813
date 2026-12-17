"""One funny text message from a houseplant to the owner who forgot to water it for a week."""
import os

ENTRY = 'You forgot to water me for a week and now I am very thirsty and dramatic about it.'
LIMIT = 160


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert "water" in ENTRY.lower()
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
