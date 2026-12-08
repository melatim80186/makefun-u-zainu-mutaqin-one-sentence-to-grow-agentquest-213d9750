"""Entry for make.fun "One Sentence to Grow AgentQuest".

Writes exactly one sentence -- the entry -- to /output/entry.txt.
Deterministic: no network, no randomness, no wall clock.
"""

import os

SENTENCE = (
    "Each daily check-in mints a dated streak card the holder can share, "
    "and anyone who opens it can claim the starter badge in one click, "
    "turning every check-in into a referral."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
