s = input()
run = 1
longest = 1
for i in range(len(s)):
    if i == 0: continue
    if s[i] == s[i-1]:
        run +=1
    else:
        longest = max(longest, run)
        run = 1
longest = max(longest, run)
print(longest)
