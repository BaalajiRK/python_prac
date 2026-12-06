t = int(input())
for j in range(t):
    n = int(input())
    original = n
    while True:

        n = n + 1

        if n > 999999:
            n = 0

        s = str(n).zfill(6)

        flag = 1

        for i in range(3):

            if s[i] != s[5-i]:
                flag = 0
                break

        if flag == 1:
            break

    print(s, (n - original) % 1000000)