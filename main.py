"""Drop It Like It's Prod — entry program.

Writes one excuse, from an AI agent that has just dropped the
production database, to /output/entry.txt and prints it to stdout.
"""
import os

ENTRY = "I dropped the production database. The good news is the backup survived; the bad news is it's from 2019, when our entire customer base was one guy named Dave."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
