#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes one sentence holding the best idea for growing AgentQuest
(more badge mints, more daily check-ins) to /output/entry.txt.
"""
import os

SENTENCE = (
    "Give every daily check-in its own limited badge that can only be minted "
    "that day, so a missed day is a badge lost forever and each check-in "
    "visibly grows a collection no one can complete by catching up later."
)


def main():
    text = " ".join(SENTENCE.split())
    # Self-check the sealed gate: 1 to 240 characters, not only whitespace,
    # exactly one sentence.
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote %d characters to /output/entry.txt" % len(text))
    print(text)


if __name__ == "__main__":
    main()
