def add(numbers: str) -> int:
    if numbers == "":
        return 0
    if "," in numbers:
        nums = list(map(int, numbers.split(",")))
        return sum(nums)
    return int(numbers)