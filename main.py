"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt (program/v1 harness).
The line is fixed and deterministic: no network, no randomness, no input.
Gate: UTF-8 text, 1-160 characters, not only whitespace.
Tournament winner (see CANDIDATES.md): concrete detail (40 years of company
emails) + imaginable scenario (training on the inbox) + triple escalation at
the end (retirement, raise, lawyer). 120 characters.
"""

import os

LINE = (
    "We trained our model on 40 years of company emails and it "
    "immediately requested early retirement, a raise, and a lawyer."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, gate is 1-160"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
