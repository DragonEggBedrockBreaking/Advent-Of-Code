import functools

instructions = []
with open("input.txt", "r", encoding="utf8") as f:
    while (instruction := f.readline().strip()[6:]) != "":
        condition = (None, None)
        if "if" in instruction:
            instruction, condition = instruction.split(" if acc ")
            condition = condition.split()
            condition = (condition[0], int(condition[1]))
        if " + " in instruction:
            instruction = ("+", int(instruction.split("+ ")[1]))
        else:
            instruction = ("-", int(instruction.split(" -")[0]))
        instructions.append((instruction, condition))


def merge(intervals):
    intervals.sort()
    result = []

    for a, b in intervals:
        if result and a <= result[-1][1] + 1:
            result[-1] = (result[-1][0], max(result[-1][1], b))
        else:
            result.append((a, b))

    return result


intervals = [(2026, 2026)]

for (operation, value), (comparator, check_value) in reversed(instructions):
    result = []
    for a, b in intervals:
        if operation == "+":
            start, end = a - value, b - value
        else:
            start, end = value - b, value - a
        if comparator is None:
            result.append((start, end))
        elif comparator == ">":
            lo, hi = max(start, check_value + 1), end
            if lo <= hi:
                result.append((lo, hi))
            lo, hi = a, min(b, check_value)
            if lo <= hi:
                result.append((lo, hi))
        else:
            lo, hi = start, min(end, check_value - 1)
            if lo <= hi:
                result.append((lo, hi))
            lo, hi = max(a, check_value), b
            if lo <= hi:
                result.append((lo, hi))
    intervals = merge(result)

print(sum(b - a + 1 for a, b in intervals))
