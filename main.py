"""Write the office one-liner entry to /output/entry.txt."""

import os

ENTRY = (
    "We automated the report, so now three people manually "
    "check that the automation worked."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
