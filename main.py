"""Entry for make.fun: Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech (plus at most one sentence of context)
to /output/entry.txt. Deterministic, stdlib only, no network, no clock,
no files outside the repository.
"""

import os

# The bounty caps one entry at 140 characters; the line below is 100.
MAX_LEN = 140

ENTRY = (
    "The surprise party went dead quiet. "
    "'SURPRISE! ...wait, nobody told you? Oh God. Oh God, I'm sorry.'"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= MAX_LEN, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry is only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
