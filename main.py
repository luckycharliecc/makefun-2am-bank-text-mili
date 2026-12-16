"""2 A.M. Bank Text: One Liner.

Judge brief, in order: a bank account texting its owner at 2 A.M.
after an impulse purchase, biggest punch on first read, a specific
purchase and amount, a surprise turn, the account's voice throughout
under 180 characters.

Shape: alert form, time and amount in clause one, one legible bank
detail (Mili, the 4.5 kg Teddy, asleep and therefore innocent), and
the last phrase flips the impulse purchase onto the owner.
"""

import os

LINE = (
    "2:07 a.m. alert: $214 for a coat for Mili, your 4.5 kg Teddy. "
    "He was asleep. You were the impulse purchase."
)


def get_line():
    # 107 characters, inside the 179-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
