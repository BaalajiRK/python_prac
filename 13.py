s = input()

unique = set(s)
n = len(unique)

d = {}
start = 0

min_len = len(s)
best_start = 0

for i in range(len(s)):

    if s[i] in d:
        d[s[i]] = d[s[i]] + 1
    else:
        d[s[i]] = 1

    while len(d) == n:

        length = i - start + 1

        if length < min_len:
            min_len = length
            best_start = start

        d[s[start]] = d[s[start]] - 1

        if d[s[start]] == 0:
            del d[s[start]]

        start = start + 1

print(min_len, best_start + 1)
print(s[best_start:best_start + min_len])