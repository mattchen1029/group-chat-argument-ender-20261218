"""Write one group-chat argument ender to /output/entry.txt."""

import os

TEXT = (
    "Official ruling: whoever sends the next message has to host, cook, "
    "and explain this entire argument to Grandma at Sunday dinner. Court adjourned."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    assert len(TEXT.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
