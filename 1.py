capacity = int(input())
n = int(input())
weights = list(map(int, input().split()))
total = 0
count = 0
for i in weights:

    if total + i <= capacity:
        total = total + i
        count = count + 1

    else:
        break
waiting = n - count
if count == n:
    print("ALL IN", total)
else:
    print(count, total, "WAITING", waiting)