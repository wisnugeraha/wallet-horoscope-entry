#!/usr/bin/env python3
"""make.fun entry: Wallet Horoscopes for Next Week.

Writes one text to /output/entry.txt: a single line, at most 20 words,
forecasting the week ahead for a crypto wallet in horoscope form.
"""
from pathlib import Path

LINE_LIMIT = 140
WORD_LIMIT = 20

# One line, at most WORD_LIMIT words: next week's horoscope for a wallet.
HOROSCOPE = (
    "Mercury says your wallet will buy the top, sell the bottom, "
    "and call it a learning experience by Friday."
)


def check_entry(text):
    """Raise ValueError unless text passes the gate: 1..LINE_LIMIT chars,
    at most WORD_LIMIT words, non-blank, one line, pure ASCII."""
    if not 1 <= len(text) <= LINE_LIMIT:
        raise ValueError(f"line is {len(text)} chars, must be 1..{LINE_LIMIT}")
    if len(text.split()) > WORD_LIMIT:
        raise ValueError(f"line is {len(text.split())} words, max {WORD_LIMIT}")
    if not text.strip():
        raise ValueError("line is blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if any(ord(ch) > 127 for ch in text):
        raise ValueError("entry must be pure ASCII for this entry")


def write_entry(path, text):
    """Write text to path (UTF-8) and verify the on-disk bytes read back."""
    path.write_text(text, encoding="utf-8")
    confirm(path)


def confirm(path):
    """Re-read the file and confirm it satisfies the gate. Returns the text."""
    data = path.read_bytes()
    try:
        back = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path} is not UTF-8: {exc}") from exc
    check_entry(back)
    if back != back.strip():
        raise ValueError("written file must not start/end with whitespace")
    return back


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = HOROSCOPE.strip()
    check_entry(text)
    entry = out / "entry.txt"
    write_entry(entry, text)
    back = confirm(entry)
    print(f"wrote {entry} ({len(back)} chars, {len(back.split())} words, gate ok)")


if __name__ == "__main__":
    main()
