"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive."""

import os

LINE = (
    "Brown butter, miso, and honey over roasted carrots — salty, nutty, "
    "caramelized, and suddenly your Tuesday side dish is wearing a tuxedo."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

# Entry for make.fun: The 3-Ingredient Home Recipe
