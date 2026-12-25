"""Write one funny line reviewing my own life in 2026."""
import os

LINE = (
    "Two stars, per my bank's review of 2026: 214 takeout orders, "
    "$41 in savings, and a fraud alert when I bought vegetables."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
