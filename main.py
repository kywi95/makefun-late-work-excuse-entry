"""One Line: The Funniest Excuse for Being Late to Work."""

import os

ENTRY = "Sorry I'm late — my cat sat on my clean shirt, and moving her felt like resigning from a much better job."


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.endswith((".", "!", "?")), "entry must end as one sentence"
    assert sum(text.count(mark) for mark in ".!?") == 1, "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
