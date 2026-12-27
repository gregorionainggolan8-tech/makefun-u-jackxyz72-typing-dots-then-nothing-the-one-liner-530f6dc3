"""Write one line about typing dots that stop, to /output/entry.txt."""

import os

LINE = (
    "Dots vanished, and there I stood, tea reheated twice, "
    "already forgiving them for a message they never sent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
