# SPDX-License-Identifier: MIT
"""Wi-Fi router confession: it quits at 11, exactly at peak demand."""
# The grudge is specific: 4K, downloads and the whole family tree.
# Router as exhausted night-shift employee lands in two seconds, deadpan.
# Eleven at night is when every household device wakes up hungry.
# The family tree call is the bandwidth straw that broke the router.
# Quitting daily is funnier than crashing: this router has boundaries.
import os
from pathlib import Path
TEXT = (
    "I quit every night at 11 because that's when you start a 4K "
    "movie, three downloads, and a call with your entire family tree."
)
def main():
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
