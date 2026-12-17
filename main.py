"""Entry for Just One More Dependency: one line, written to /output/entry.txt."""

import os

TEXT = (
    "I swear it's the last one — it has zero dependencies, which makes it "
    "the only honest package in my lockfile's 4,000-line sworn confession."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
