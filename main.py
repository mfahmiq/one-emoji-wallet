"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji — the tournament champion — verbatim to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it.

The entry is a fixed string: no network, no file reads, no randomness,
no secrets. The program's only job is to deliver the chosen emoji
unchanged, byte for byte, every run.
"""

import os
import sys
from pathlib import Path

# The champion emoji, chosen by an internal pairwise tournament over
# 12 candidate wallet moods, judged against the published judge brief
# in weight order (shows the wallet; funniest; most painfully accurate;
# instantly understood by every trader; exactly one emoji).
# 💸 MONEY WITH WINGS — the money is flying out of the wallet.
ENTRY = "\U0001F4B8"


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Exactly one emoji, nothing else: no words, no letters, no numbers,
    # no punctuation, no trailing newline, no extra whitespace.
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
