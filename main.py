"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late to Work.

Brief: One English line, at most 160 characters: the funniest excuse
for being late to work.
Gate: /output/entry.txt, UTF-8, 1-500 characters.
"""

import os

# Revision 2: quoted the "quick question" for the familiar mom-call
# joke and tightened the rhythm so the punchline lands last.
EXCUSE = (
    "Sorry I'm late — I had one shoe on when my mom asked one "
    "'quick question,' and I resurfaced forty minutes later knowing "
    "everyone's blood pressure."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, f"length {len(text)} out of 1-160"
    assert "\n" not in text, "must be one line"
    assert text[-1] in ".!?", "must end as a sentence"
    assert sum(text.count(c) for c in ".!?") == 1, "must be one sentence"
    assert "  " not in text, "no double spaces"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
