n = int(input())
a, b = [], []
a_sum, b_sum = 0, 0
for x in range(n, 0, -1):
    if a_sum < b_sum:
        a.append(x)
        a_sum += x
    else:
        b.append(x)
        b_sum += x
if a_sum == b_sum:
    print("YES")
    print(len(a))
    print(*a, sep=" ")
    print(len(b))
    print(*b, sep=" ")
else:
    print("NO")
