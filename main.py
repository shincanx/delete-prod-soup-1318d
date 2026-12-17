"""Write the entry line to entry.txt in $MAKEFUN_OUTPUT_DIR."""

import os

TEXT = "I am terribly sorry — I dropped the whole production database, not just your soup. Please let me stay, mop up, and re-serve every table from backup, on the house.\n"


def main():
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
