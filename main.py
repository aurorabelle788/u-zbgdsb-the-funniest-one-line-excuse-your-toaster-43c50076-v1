"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You shake me over the sink like a maraca instead of emptying "
    "my crumb tray, so I cremated your toast as an eviction notice."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
