"""Write the pillow's one-line alibi to the entry file."""

import os

LINE = "At 3 a.m. he whispered his ex's name into me, so I let him oversleep—someone in that bed had to show some loyalty."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
