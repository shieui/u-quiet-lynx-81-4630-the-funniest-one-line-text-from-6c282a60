"""One line the cat would text its human at 3 a.m.

Built from the cat's greeting, the offence it committed, and the
grievance that supposedly justifies it, inside 120 characters.
"""

import os

GREETING = "hi."
OFFENCE = "I sat on your face at 3 a.m."
GRIEVANCE = "the food bowl is empty in a way that feels personal"


def cat_text() -> str:
    line = f"{GREETING} {OFFENCE} because {GRIEVANCE}."
    if len(line) > 120:
        raise ValueError(f"cat text is {len(line)} characters, over the 120 gate")
    # One line, unmistakably a 3 a.m. cat: the hour and the empty
    # bowl both have to be in it, and the cat never apologises.
    if "\n" in line or "3 a.m." not in line or "food bowl" not in line:
        raise ValueError("the text must be one 3 a.m. cat line about the bowl")
    if "sorry" in line.lower():
        raise ValueError("the cat does not apologise")
    return line


def deliver(line: str) -> None:
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, target)


if __name__ == "__main__":
    deliver(cat_text())
