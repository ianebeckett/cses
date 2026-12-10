n = int(input())
nums = list(map(int, input().split()))
have = set(nums)
for x in range(1, n + 1):
    if x not in have:
        print(x)
