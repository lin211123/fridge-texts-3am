"""The Fridge Texts at 3AM.

Writes one line, at most 160 characters, to /output/entry.txt:
the text a fridge sends its owner at 3am. Dry, slightly needy,
oddly observant about the kitchen after midnight. Third visit
tonight, the cheese being 'just checked on', no eggs, and the
fridge refusing to be a nightlight. Lowercase, like a real text.
"""

import os

LINE = (
    "hey, it's me. third visit tonight. the cheese you keep 'just checking on' "
    "is fine, but we're out of eggs and i'm not a nightlight."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
