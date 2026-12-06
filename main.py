import os

LINE = (
    "Tab one fixed 'teh'; tabs 2-47 are peer review — "
    "I never ship a correction without consensus."
)


def main():
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
