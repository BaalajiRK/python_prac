n = int(input())
a = list(map(int, input().split()))
total = 0
for i in a:
    total = total + i
if total % n != 0:
    print(-1)
else:
    avg = total // n
    balance = 0
    moves = 0
    for i in a:
        balance = balance + (i - avg)
        moves = moves + abs(balance)

    print(moves)