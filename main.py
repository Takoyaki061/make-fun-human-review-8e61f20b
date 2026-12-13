"""Write a one-line product review of being human to /output/entry.txt."""

import os

# Revision after the critique-pick: drop "yet / it is" padding, and swap
# "a houseplant it keeps killing" for "every houseplant entrusted to it" so
# the sunlight-needing human-as-houseplant irony lands as the final punch.
REVIEW = (
    "Mine needs food, sleep, praise and sunlight, insists it's an "
    "independent adult, and has killed every houseplant entrusted to it: "
    "\u2605\u2605\u2605\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
