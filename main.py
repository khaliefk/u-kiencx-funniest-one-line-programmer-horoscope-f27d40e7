import os

LINE = "Libra: Venus in your seventh house says reply gently today; your LGTM rubber stamp will finally read past the title and discover principles."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
