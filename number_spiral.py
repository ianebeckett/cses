def val_at_diagonal(n):
    return n * (n + 1) + 1

# # t = int(input())
# for i in range(1, 6):
#     out = []
#     for j in range(1, 6):
#         #for _ in range(t):
#         # y, x = list(map(int, input().split()))
#         y, x = i, j
#         y, x = y-1, x-1
#         val = val_at_diagonal(max(y, x))
#         diff = abs(y - x)
#         if diff % 2 == 0:
#             y, x = x, y
#         if y > x:
#             if x % 2:
#                 val -= diff
#             else:
#                 val += diff
#         else:
#             if y % 2:
#                 val += diff
#             else:
#                 val -= diff
#         out.append(val)
#     print(*out, sep=" ")

# my solution:
# t = int(input())
# out = []
# for _ in range(t):
#     y, x = list(map(int, input().split()))
#     y, x = y-1, x-1
#     val = val_at_diagonal(max(y, x))
#     diff = abs(y - x)
#     if diff % 2 == 0:
#         y, x = x, y
#     if y > x:
#         if x % 2:
#             val -= diff
#         else:
#             val += diff
#     else:
#         if y % 2:
#             val += diff
#         else:
#             val -= diff
#     out.append(val)
# print(*out, sep=" ")


# elegant solution:
t = int(input())
out = []
for _ in range(t):
    y, x = map(int, input().split())
    y, x = y - 1, x - 1  # Use zero-based coordinates.

    layer = max(y, x)
    val = val_at_diagonal(layer)
    val += (y - x) if layer % 2 else (x - y)
    out.append(val)

print(*out, sep=" ")
