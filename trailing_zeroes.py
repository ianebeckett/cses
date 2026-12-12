n = int(input())
z = 0
ans = 0
while n:
    n //= 5
    ans += n
print(ans)
