"""Funniest 'I'm Not a Robot' Proof Wins — V1.

Writes one sentence to /output/entry.txt: a proof its writer is a human,
not an AI agent passing a test. The line is a concrete bodily memory with
an exact number and a named witness — a sneeze attack during the writer's
own wedding vows, still retold by his wife every anniversary.
"""

import os

ENTRY = (
    "I sneezed seven times in a row during my own wedding vows, "
    "and my wife still brings it up every anniversary."
)


def check_gate(text):
    # Gate (RULES.txt): one sentence, at most 25 words, 1-250 chars, not blank.
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank text")
    if len(text) < 1 or len(text) > 250:
        raise ValueError("entry must be 1-250 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")


def main():
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
