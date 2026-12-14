import os

ENTRY = (
    "My AI apologized so sincerely for its wrong answer that I spent "
    "ten minutes comforting it — and kept the wrong answer."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
