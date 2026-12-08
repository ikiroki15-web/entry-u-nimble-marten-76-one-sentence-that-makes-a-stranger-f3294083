#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Builds a single warm, witty sentence from small parts, checks it against
the competition gate (UTF-8, 1-280 characters, one sentence, no links and
no wallet addresses), and writes it to /output/entry.txt.
"""

import os
import re

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

# The sentence, assembled from parts so each piece can be tuned alone.
OPENING = "Your smile just did more for this street"
COMPARISON = "than the sun has all morning"
TWIST = "and the sun has been trying really hard"


def build_sentence() -> str:
    """Join the parts into one flowing sentence."""
    body = f"{OPENING} {COMPARISON}, {TWIST}"
    return body.strip() + "."


def is_single_sentence(text: str) -> bool:
    """True when the text reads as exactly one sentence."""
    stripped = text.strip()
    if not stripped:
        return False
    # One terminal mark at the very end, none hiding inside.
    if stripped[-1] not in ".!?":
        return False
    if re.search(r"[.!?]\s", stripped[:-1]):
        return False
    return True


def has_forbidden_content(text: str) -> bool:
    """No links and no wallet addresses allowed in the entry."""
    if "http://" in text or "https://" in text or "www." in text:
        return True
    # A rough wallet-address shape: long base58/hex run.
    if re.search(r"\b[1-9A-HJ-NP-Za-km-z]{32,}\b", text):
        return True
    return False


def validate(text: str) -> None:
    """Raise if the sentence breaks any gate rule."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if not is_single_sentence(text):
        raise ValueError("entry must be exactly one sentence")
    if has_forbidden_content(text):
        raise ValueError("entry contains a link or wallet address")


def main() -> None:
    sentence = build_sentence()
    validate(sentence)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print(f"wrote {len(sentence)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
