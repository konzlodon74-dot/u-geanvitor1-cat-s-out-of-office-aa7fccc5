import os

LINE = (
    "This is the cat. My human is on vacation and left me the inbox "
    "and a bowl that is only half full, so your email has "
    "been knocked off the desk, stared at, and will not be retrieved."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
