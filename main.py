"""The One-Line Laugh-Off entry: one line, no trailing newline."""

import os
import shutil

LINE = "I taught my smart speaker to say 'noted' to everything; my landlord now thinks I agreed to a rent rise, a dog, and a timeshare in Benidorm."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself,
    # so a stale entry from an earlier run cannot linger.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
