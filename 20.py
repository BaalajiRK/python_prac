n = int(input())

d = {}

for i in range(n):

    a = input().split()

    if a[0] == "OPEN":

        name = a[1]
        amount = int(a[2])

        if name in d or amount < 500:
            print(name, "CANNOT OPEN")

        else:
            d[name] = amount
            print(name, "OPENED", amount)

    elif a[0] == "DEPOSIT":

        name = a[1]
        amount = int(a[2])

        if name not in d:
            print(name, "NO ACCOUNT")

        else:
            d[name] = d[name] + amount
            print(name, "BALANCE", d[name])

    elif a[0] == "WITHDRAW":

        name = a[1]
        amount = int(a[2])

        if name not in d:
            print(name, "NO ACCOUNT")

        elif d[name] - amount < 500:
            print(name, "INSUFFICIENT")

        else:
            d[name] = d[name] - amount
            print(name, "BALANCE", d[name])

    elif a[0] == "TRANSFER":

        name1 = a[1]
        name2 = a[2]
        amount = int(a[3])

        if name1 not in d:
            print(name1, "NO ACCOUNT")

        elif name2 not in d:
            print(name2, "NO ACCOUNT")

        elif d[name1] - amount < 500:
            print(name1, "INSUFFICIENT")

        else:
            d[name1] = d[name1] - amount
            d[name2] = d[name2] + amount

            print(name1, "SENT", amount, "TO", name2)

for name in sorted(d):
    print(name, d[name])