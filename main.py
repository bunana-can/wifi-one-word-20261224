"""One word for the Wi-Fi speed right now, plus a punchy note.

Writes the entry to /output/entry.txt for the make.fun harness.
The note stays within eight words and the whole line within
180 characters, as the bounty requires.
"""

import os

WORD = "Dial-up"
NOTE = "grandma's modem just sent condolences"
ENTRY = f"{WORD}: {NOTE}."


def main() -> None:
    assert len(WORD.split()) == 1 and WORD.strip()
    assert 1 <= len(NOTE.split()) <= 8, NOTE
    assert len(NOTE) <= 100, len(NOTE)
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
