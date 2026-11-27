"""The Production Database Apology: writes one line to /output/entry.txt."""
import os

LINE = "Sorry, I deleted production. In my defense, it said 'prod' and I assumed that was short for 'probably don't need'."


def check(line: str) -> None:
    # The gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not line.strip() or len(line) > 200:
        raise SystemExit(f"entry fails the gate: {len(line)} chars")


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
