"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices, for make.fun.

Prints the line and writes it to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), where the grader reads it.
"""

import os

LINE = (
    "Three stars: he calls me dinner at midnight, cries about his "
    "choices by 12:03, and still buys me in bulk."
)


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
