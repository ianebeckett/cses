n = int(input())
if 1 < n < 4:
    print("NO SOLUTION")
else:
    result: list[int] = []
    result.extend(i * 2 for i in range(1, (n//2) + 1))
    result.extend((i * 2)-1 for i in range(1, (n//2) + 1))
    if n % 2: result.extend([n])
    print(*result, sep=" ")
