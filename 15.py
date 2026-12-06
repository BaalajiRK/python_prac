a = input().upper().split()

menu = {
    'T': ['Tea', 10],
    'C': ['Coffee', 15],
    'S': ['Samosa', 12],
    'V': ['Vada', 8],
    'P': ['Puff', 20]
}

count = {
    'T': 0,
    'C': 0,
    'S': 0,
    'V': 0,
    'P': 0
}

invalid = 0
total = 0

for i in a:

    if i in menu:
        count[i] = count[i] + 1
    else:
        invalid = invalid + 1

for i in menu:

    if count[i] > 0:

        amount = count[i] * menu[i][1]

        print(menu[i][0], "x", count[i], "=", amount)

        total = total + amount

print("Invalid codes:", invalid)
print("Total:", total)