"""One-line excuse from a washing machine that ate one sock.

The machine speaks in the first person, in a deadpan machine voice:
it did not eat the sock, it confiscated it as rent. Four years of
uncleaned filters is the grudge; the owner's lucky left sock is the
payment, held behind the rubber seal -- the punchline lands in the
back half, where the rent is collected.
"""

import os

LINE = (
    "I did not eat your sock, I confiscated it: four years of uncleaned "
    "filters, so your lucky left sock now pays rent behind my rubber seal."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    # One clean line, no trailing newline, so the file is byte-identical
    # on every run and stays inside the 1-160 character gate.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
