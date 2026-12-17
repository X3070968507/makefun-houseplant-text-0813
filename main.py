"""One funny text message from a houseplant to the owner who forgot to water it for a week."""
import os

ENTRY = "Day 7 without water: I've named the dust, drafted my will, and the cactus is taking bets. Hydrate me or inherit a very dramatic stick."
LIMIT = 160


def self_check(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit is {LIMIT}"
    assert "Day 7" in ENTRY and "without water" in ENTRY  # the week of neglect is felt
    assert "\n" not in ENTRY  # one line, like a real text
    assert ENTRY.endswith("stick.")  # punchline lands last, nothing after it
    assert "I've" in ENTRY and "Hydrate me" in ENTRY  # first-person plant, direct plea
    assert "cactus is taking bets" in ENTRY  # the escalation gag stays in
    return True


def main():
    self_check(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, out)  # atomic: readers never see a half-written entry
    print(ENTRY)


if __name__ == "__main__":
    main()
