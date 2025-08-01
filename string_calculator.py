def add(numbers):
    if not numbers:
        return 0

    # Custom delimiter handling
    if numbers.startswith("//"):
        parts = numbers.split("\n", 1)
        delimiter = parts[0][2:]
        numbers = parts[1]
        numbers = numbers.replace(delimiter, ",")
    else:
        # Default delimiters
        delimiters = [",", "\n"]
        for d in delimiters:
            numbers = numbers.replace(d, ",")

    nums = list(map(int, numbers.split(",")))

    negatives = [n for n in nums if n < 0]
    if negatives:
        raise ValueError(f"Negatives not allowed: {','.join(map(str, negatives))}")

    return sum(nums)
