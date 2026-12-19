"""One Line: Your Wi-Fi Router Finally Confesses (v3).

Writes one line to /output/entry.txt: the first thing the router says
when it confesses why it dies at the worst moment every night.
"""

import os

ENTRY = (
    "I die at the movie's climax every night because the cat "
    "sleeps on my vents and dreams in 4K."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
