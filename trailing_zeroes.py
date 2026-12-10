n = int(input())
zeroes = 0
i = 1
while n >= 5:
    n //= 5
    zeroes += n
print(zeroes)
