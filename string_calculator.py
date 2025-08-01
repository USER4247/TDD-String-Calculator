import re

def add(numbers):
    if not numbers:
        return 0

    # Custom delimiter logic
    if numbers.startswith("//"):
        header, numbers = numbers.split("\n", 1)

        # Multi-char delimiter(s) in square brackets
        delimiters = re.findall(r"\[(.*?)\]", header)
        if not delimiters:
            # Single-char delimiter like //;\n
            delimiters = [header[2:]]

        # Replace all delimiters with commas
        for delim in delimiters:
            numbers = numbers.replace(delim, ",")

    else:
        # Default delimiters
        for d in [",", "\n"]:
            numbers = numbers.replace(d, ",")

    nums = list(map(int, numbers.split(",")))
    nums = [n for n in nums if n <= 1000]

    negatives = [n for n in nums if n < 0]
    if negatives:
        raise ValueError(f"Negatives not allowed: {','.join(map(str, negatives))}")

    return sum(nums)
