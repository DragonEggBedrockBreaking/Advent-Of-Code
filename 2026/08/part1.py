with open("input.txt", "r", encoding="utf8") as f:
    seed = f.readline().strip().split()[1]
    start = int(f.readline().strip().split()[2])
    length = int(f.readline().strip().split()[2])

count = 1
while len(seed) < start + length:
    seed += seed[count-1:2*count-1][::-1]
    count += 1

print(seed[start-1:start+length-1])