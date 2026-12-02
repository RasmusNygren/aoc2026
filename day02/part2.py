from collections import Counter

def solution():
    f = open(0).read().strip()
    pattern = "roygbv"
    index = {k: i for i, k in enumerate(pattern)}

    counter = Counter(f)
    new = ""
    for p in "rvbgyo":
        new += p * counter[p]

    sol = 0
    prev = "r"
    for move in new:
        sol += ((index[move] - index[prev]) % len(pattern)) or 6
        prev = move
    return sol


if __name__ == "__main__":
    print(solution())
