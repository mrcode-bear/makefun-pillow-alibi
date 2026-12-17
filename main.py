"""The Pillow's Alibi: One Funny Line.

One line, at most 200 characters, in the pillow's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "I was under his head all night, officer; if he dreamed about his "
    "ex, that's between him, his subconscious, and the drool on my "
    "left corner."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
