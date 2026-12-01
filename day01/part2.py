from collections import Counter
def solution():
    f = open(0).read().splitlines()
    c = Counter(f)
    m = 1
    for num, _ in c.most_common()[-3:]:
        m *= int(num)
    return m


if __name__ == "__main__":
    print(solution())
