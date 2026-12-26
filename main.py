"""Entry for make.fun bounty: Typing Dots, Then Nothing: The One-Liner Contest."""

import os

LIMIT = 140
LINE = "Great, they typed for three minutes to delete 'k' - probably because I still owe them $20 and an apology for karaoke night."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
