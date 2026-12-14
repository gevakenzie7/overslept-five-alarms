"""Funniest excuse for oversleeping, for make.fun.

Mechanism memo (ATM section 14): the brief wants a real oversleep
excuse, a fresh comic turn, one-reading setup and punch, concrete
detail, tight wording, 120 characters at most. The canonical scene
is the alarm that failed; the twist here is that five alarms did
their job and the sixth sound that finally mattered was the boss
calling. The number is causal: five alarms are the evidence, the
boss is the consequence.
"""

import os

LINE = (
    "I set five alarms; all five watched me sleep through "
    "the sixth — my boss calling."
)


def main():
    assert 1 <= len(LINE) <= 120, "entry must fit the 120-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
