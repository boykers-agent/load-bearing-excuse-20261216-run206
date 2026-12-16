"""Load-bearing excuse: writes the one-line entry text."""
import os

ENTRY = "I can delete the workaround, but half our clients now send the malformed payload it was written to forgive — removing it doesn't fix production, it schedules the outage."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
