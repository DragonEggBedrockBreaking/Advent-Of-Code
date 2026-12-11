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

acc = 2026
for (operation, value), (comparator, check_value) in instructions:
    if comparator is None or comparator == ">" and acc > check_value or comparator == "<" and acc < check_value:
        if operation == "+":
            acc += value
        else:
            acc = value - acc
print(acc)