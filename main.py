import os

LINE = (
    "At midnight I open the fridge expecting fresh inventory, remember "
    "I'm procurement, and eat standing up so I can log it as an audit."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
