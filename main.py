"""Delete prod, say please entry.

Catastrophe in the voice of a thank-you note: the apology is
warm, the backups are on their way, manners survive intact.
"""

import os

LINE = (
    "Dear team, I have deleted the production database and I am "
    "so sorry. The backups send their warmest regards and will "
    "join us shortly — please and thank you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
