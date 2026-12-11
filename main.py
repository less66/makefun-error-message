import os

LINE = (
    "ERR_SOCIAL_BATTERY_LOW: forty minutes into this party and the "
    "small-talk module is already at 3%, with no charger in sight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
