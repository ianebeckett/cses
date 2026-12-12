import sys


def set_io(file_name: str = ""):

    # if file_name:
    #     sys.stdin = open(f"{file_name}.in", "r")
    #     sys.stdout = open(f"{file_name}.out", "w")

    pass


sys.setrecursionlimit(2000)
input = sys.stdin.buffer.readline
INF = 10**18


def places(n):
    # ((n**2) Choose 2)
    return ((n**2) * ((n**2) - 1)) // 2


def knight_moves(n):
    # two moves per rectangle * two orientations = 4
    return 4 * (n - 1) * (n - 2)


def solve() -> None:
    n = int(input())
    for i in range(1, n + 1):
        print(places(i) - knight_moves(i))


def main() -> None:
    set_io()
    t = 1
    # t = int(input())
    for _ in range(t):
        solve()


if __name__ == "__main__":
    main()
