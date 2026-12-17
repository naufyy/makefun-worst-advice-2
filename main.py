import os

ENTRY = (
    '"Invest in what you understand" — I understood pizza, so I bought '
    "the franchise; the oven understands me back every night, 6 years running."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
