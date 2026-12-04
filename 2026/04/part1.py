with open("input.txt", "r", encoding="utf8") as f:
    lines = f.read().splitlines()

def cycle_length(line: str) -> int:
    for length in range(1, len(line)):
        success = True
        chars_tried = ["?"] * length
        for i, char in enumerate(line):
            if char == "?":
                continue
            if chars_tried[i % length] == "?":
                chars_tried[i % length] = char
            elif chars_tried[i % length] != char:
                success = False
                break
        if success:
            return length
    return len(line)

print(sum(map(cycle_length, lines)))
