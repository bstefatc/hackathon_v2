"""Privacy filter for guide texts (SG-05, SG-06, SG-10, D-20): no time, shift or person's name."""
import re

from .notes import TIME_OR_SHIFT

# A capitalised word right after "elf", "veteran", "newcomer" or "new elf" (the keyword in any case).
PERSON = re.compile(r"\b(?i:newcomer|new elf|veteran|elf)\s+[A-Z][a-z]+")


def names_person_time_or_shift(text: str) -> bool:
    return bool(TIME_OR_SHIFT.search(text) or PERSON.search(text))
