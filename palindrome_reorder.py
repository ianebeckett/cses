import sys
from collections import Counter


def set_io(file_name: str = ""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass


sys.setrecursionlimit(2000)
INF = 10**18


def solve() -> None:
    s: str = input()
    count = Counter(s)
    mid: str | None = None

    for ch, cnt in count.items():
        if count[ch] % 2 == 1:
            if mid:
                # mult odd chars
                print("NO SOLUTION")
                return
            else:
                mid = ch

    # even with an odd char
    if mid and len(s) % 2 == 0:
        print("NO SOLUTION")
        return

    # make palindrome
    a = []
    b = []

    for ch, cnt in count.items():
        a.extend((ch) * (cnt // 2))
        b.extend((ch) * (cnt // 2))

    if mid:
        a.append(mid)

    a.extend(reversed(b))

    print("".join(a))


def main() -> None:
    set_io()
    t = 1
    # t = int(input())
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
