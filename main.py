"""Write the one-line SOL call to /output/entry.txt."""

import os

LINE = (
    "Tomorrow SOL/USD closes at $66.85: perp shorts trapped under "
    "today's $63.27 high must stop-buy through it, and their forced "
    "exit becomes the rally."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
