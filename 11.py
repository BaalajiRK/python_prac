n, b = map(int, input().split())
a = list(map(int, input().split()))

d = {0: 1}
pos = {0: -1}

total = 0
count = 0
longest = 0

for i in range(n):
    total = total + a[i]

    if total - b in d:
        count = count + d[total-b]

        length = i - pos[total-b]

        if length > longest:
            longest = length

    if total in d:
        d[total] = d[total] + 1
    else:
        d[total] = 1
        pos[total] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)