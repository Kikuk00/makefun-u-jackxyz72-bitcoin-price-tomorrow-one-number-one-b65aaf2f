"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single fixed entry line -- one exact Bitcoin price in USD plus one
sentence of concrete reasoning -- to entry.txt in the output directory.

The price is the call for the Binance BTC/USDT daily close at 00:00 UTC on
2026-12-07 (the day after the entry deadline).

Deterministic, stdlib-only, no network, no randomness, no file reads.
"""

import os

# The entry: one exact price call ($44,500) plus one sentence of reasoning
# naming a level ($41,000 capitulation low), a catalyst ($3.8B liquidations
# flushing leverage) and a mechanism (exhausted sellers + short covering).
LINE = (
    "$44,500 \u2014 the $41,000 capitulation low held after $3.8B of "
    "liquidations flushed out the leverage, and exhausted sellers plus "
    "short covering fuel the bounce."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Validate the entry text against the competition gate."""
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280-char limit")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    # Exactly one line: the only control character allowed is the single
    # trailing newline.
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be exactly one line ending in a single newline")
    if text != text.strip() + "\n":
        raise ValueError("entry has leading or trailing whitespace beyond the newline")
    for ch in text:
        if ord(ch) < 32 and ch != "\n":
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    # Must be encodable as UTF-8 (the gate reads it as UTF-8 text).
    text.encode("utf-8")


def main() -> None:
    text = LINE + "\n"
    validate(text)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))

    # Re-read what was written and re-validate it, so the file on disk is
    # exactly what was checked.
    with open(path, "rb") as f:
        written = f.read()
    validate(written.decode("utf-8"))
    assert written == text.encode("utf-8")


if __name__ == "__main__":
    main()
