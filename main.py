"""Write the single entry line for the grader."""

import os

LINE = (
    "Mum said the last pie was for whoever had been good all year. "
    "I checked the bathroom log while you opened stockings: "
    "only I never lied about flossing."
)


def main():
    # Gate: one line, at most 160 characters.
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
