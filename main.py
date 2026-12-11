"""Entry for "Restart Required to Update: The Honest One-Line Popup".

Writes one brutally honest restart popup line to /output/entry.txt.
"""

import os

# The popup line: brutally honest, mid-work, worst possible moment.
POPUP_LINE = (
    "Restart required. Your render is at 98%, your resignation email "
    "is still a draft, and the password you just typed is about to "
    "evaporate. We picked this exact second on purpose. [Restart now]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POPUP_LINE)


if __name__ == "__main__":
    main()
