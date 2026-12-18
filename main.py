"""Last Cookie Excuse — one-line make.fun bounty entry (114 characters)."""

import os

ENTRY = "It looked so lonely waiting for Santa that I adopted the last Christmas cookie — and gave it a home in my stomach."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
