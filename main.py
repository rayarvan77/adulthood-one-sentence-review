"""Adulthood, Reviewed in One Sentence.

One sentence, in the voice of a product review of being an adult:
witty, painfully honest, and true for almost everyone. Deterministic,
standard library only, no network: it prints the review and writes it
to /output/entry.txt for the make.fun house judge.
"""

import os

ENTRY = (
    "Five stars for freedom, one star because the Wi-Fi bill, "
    "the laundry, and the existential dread all arrive on the "
    "same Tuesday."
)


def main() -> None:
    # The gate allows 1 to 160 characters and the brief allows at most
    # 25 words in a single sentence; fail loudly rather than hand the
    # judge a review the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-160")
    if len(ENTRY.split()) > 25:
        raise SystemExit("entry is over 25 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
