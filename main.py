"""One Egg, One Seriously Upgraded Breakfast — make.fun entry."""

import os

ENTRY = (
    "Crack one egg into sizzling chili crisp, fry till the edges turn "
    "lacy and golden, then spoon the crunchy bits over the molten "
    "yolk: fiery, salty, done in two minutes."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
