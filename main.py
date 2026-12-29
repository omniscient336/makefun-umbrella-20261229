"""One-line excuse an umbrella gives for giving up in a storm.

Draft pick: the humiliation limit in front of the boss beat the contract
draft because it is shameless yet almost reasonable, with the bus splash
as the specific everyday detail.
Verified locally after a run: 120 characters, one sentence.
"""

import os

LINE = "I survived a hundred drizzles and one bus splash, but sideways rain in front of your boss exceeded my humiliation limit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
