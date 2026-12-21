import re

TRIGGERS = {"meow": "Meow", "meowmale": "FemBoy", "uwu": "uwu"}
PATTERN = re.compile(r"\b(meowmale|meow|uwu)\b", re.I)


def folder_for(content):
    match = PATTERN.search(content)
    return TRIGGERS[match.group().lower()] if match else None
