"""Write the one-sentence left-on-read excuse to /output/entry.txt.

The excuse blames the cat, who read the message by sitting on the
phone and found it unworthy of a reply -- a verdict no owner dares
overrule.
"""

import os

SENTENCE = (
    "My cat sat on my phone, read your message with her whole body, "
    "and judged it unworthy of a reply, and I was too afraid to "
    "overrule her."
)


def main():
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
