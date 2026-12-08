from math import ceil, sqrt

with open("input.txt", "r", encoding="utf8") as f:
    seed = f.readline().strip().split()[1]
    seed_len = len(seed)
    start = int(f.readline().strip().split()[2]) + 100000000000000
    length = int(f.readline().strip().split()[2])


def find_char(index: int) -> str:
    """
    seed = {s1}{s2}...{sn}
    start = x
    length = l

    at any position N:
    len(password) <= len(seed) + 1 + 2 + ... + count
                   = len(seed) + (count)(count+1)/2
    count^2 + count - 2(len(password) - len(seed)) = 0
    count = ceil(-1 + sqrt(1 + 8(len(password) - len(seed))) / 2)
    Normalise the password length up to integer count (i.e. enforce our len(password) formula earlier)

    Suppose password = {s1}{s2}...{sn}...{s_(end-count+1)}{sN}...{s_end}
    Then {sN} = {s_(count*2-1-(end-N)}
    """
    if index <= seed_len:
        return seed[index-1]

    count = ceil((-1 + sqrt(1 + 8 * (index - seed_len))) / 2)
    previous_length = seed_len + count * (count - 1) // 2
    previous_index = previous_length + 2 * count - index
    return find_char(previous_index)


solution = ""
for i in range(start, start+length):
    solution += find_char(i)
print(solution)
