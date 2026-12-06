n = int(input())
a = input().split()

d = {}
start = 0

max_len = 0
best_start = 0

for i in range(n):

    word = a[i].lower()

    if word in d and d[word] >= start:
        start = d[word] + 1

    d[word] = i

    length = i - start + 1

    if length > max_len:
        max_len = length
        best_start = start

print(max_len)

for i in range(best_start, best_start + max_len):
    print(a[i], end=" ")