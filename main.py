"""Second Sock Day: one tiny invented holiday for today.

Running this program writes the holiday to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to
/output when the variable is not set.
"""

import os

HOLIDAY_NAME = "Second Sock Day"
CELEBRATION = (
    "Wear two socks that have never met and introduce them "
    "properly before breakfast."
)
ENTRY = HOLIDAY_NAME + " — " + CELEBRATION


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140 character gate"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
