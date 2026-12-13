import os

ENTRY = "Fridge light here: at 3 a.m. you ate cold lasagna from the tray, mumbling 'just leveling it,' and at breakfast you'll blame the cat — the cat can't hold a fork."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
