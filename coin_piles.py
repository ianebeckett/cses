import sys


def set_io(file_name: str = ""):

    if file_name:
        sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")


input = sys.stdin.buffer.readline


memo = {
    (0, 0): "NO",
    (0, 1): "NO",
    (0, 2): "NO",
    (1, 0): "NO",
    (1, 1): "NO",
    (1, 2): "YES",
    (2, 0): "NO",
    (2, 1): "YES",
}


def solve() -> None:
    a, b = list(map(int, input().split()))
    if a > b:
        a, b = b, a
    if (a, b) in memo:
        print(memo[(a, b)])
        return

    states = set()
    while (a, b) not in memo and (b, a) not in memo:
        states.add((a, b))
        # states.add((b, a)) # can I make this redundant?
        a -= 1
        b -= 2
        # do I also need to do a-2,b-1?
    ans = memo[(a, b)]
    # I thought this would save time for repeat tests
    # for a, b in states:
    #     memo[(a, b)] = ans
    print(ans)


def main() -> None:
    set_io()
    t = int(input())
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
