"""The 2 AM Fridge Excuse - entry.

Prints the entry (66 characters).
"""

ENTRY = "I didn't eat them; I archived them internally for quality control."


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
