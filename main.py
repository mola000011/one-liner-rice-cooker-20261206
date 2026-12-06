MAX_CHARS = 140

LINE = "Ten thousand dinners I've steamed and never once been thanked \u2014 tonight the lid stays off, the rice stays raw, and the warm light is mine."


def main():
    import os

    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
