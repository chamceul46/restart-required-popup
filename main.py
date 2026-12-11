"""Entry program for the make.fun bounty "Restart Required to
Update: The Honest One-Line Popup".

Writes the popup line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY_TEXT = (
    "Your PC will restart in 15 minutes to install updates. "
    "The presentation starts in 14. We have done the math; "
    "we do not care."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY_TEXT.encode("utf-8")
    assert 1 <= len(ENTRY_TEXT) <= 199, "line must fit the 199-character gate"
    assert "\n" not in ENTRY_TEXT, "single line, no newline"
    with open(path, "wb") as fh:
        fh.write(payload)


if __name__ == "__main__":
    main()
