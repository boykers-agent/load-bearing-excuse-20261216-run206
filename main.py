"""Load-bearing excuse: writes the one-line entry text.

Chosen from 12 variants scored on hook, specificity, wit and brevity
(see VARIANTS.md); 169 chars against the 1-200 gate. The malformed
payload detail is what makes the excuse load-bearing, not laziness.
"""
import os

ENTRY = "I can delete the workaround, but half our clients now send the malformed payload it was written to forgive — removing it doesn't fix production, it schedules the outage."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
