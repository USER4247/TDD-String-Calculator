import re

def add(numbers: str) -> int:
    if numbers == "":
        return 0
    parts = re.split(r"[,\n]", numbers)
    return sum(map(int, parts))