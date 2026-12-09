"""Robot-proof one-liner: a single sentence proving a human wrote it.

The entry is one sentence, at most 25 words, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when unset).
"""

import os

# The proof is a small, involuntary human reflex: apologizing to furniture
# and then worrying about its feelings, something no model would ever do.
ENTRY = "I apologized out loud to a chair I walked into, then stood there checking whether it was mad at me."


def main():
    words = ENTRY.split()
    assert 1 <= len(words) <= 25, "entry must be 1-25 words"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
