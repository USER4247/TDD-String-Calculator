def add(numbers):
    if not numbers:
        return 0

    delimiter = [',', '\n']

    if numbers.startswith("//"):
        parts = numbers.split("\n", 1)
        custom_delim = parts[0][2:]
        delimiter.append(custom_delim)
        numbers = parts[1]

    import re
    pattern = '|'.join(map(re.escape, delimiter))
    nums = re.split(pattern, numbers)
    return sum(int(num) for num in nums if num)
