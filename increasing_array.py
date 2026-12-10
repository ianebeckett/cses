n = int(input())
nums = list(map(int, input().split()))
m = 0
for i in range(len(nums)):
    if i == 0: continue
    diff = nums[i-1] - nums[i]
    if diff > 0:
        nums[i] += diff
        m += diff
print(m)
