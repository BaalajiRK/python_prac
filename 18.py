n = int(input())

inside = {}
collected = 0

for i in range(n):

    a = input().split()

    action = a[0]
    car = a[1]

    h, m = map(int, a[2].split(":"))

    time = h * 60 + m

    if action == "IN":

        if car in inside:
            print(car, "ALREADY INSIDE")

        else:
            inside[car] = time

    else:

        if car not in inside:
            print(car, "NOT FOUND")

        else:

            stay = time - inside[car]

            if stay <= 60:
                fee = 20
            else:
                fee = 20 + ((stay - 1) // 60) * 10

            print(car, "paid", fee, "for", stay, "min")

            collected = collected + fee

            del inside[car]

print("Still inside:", len(inside))
print("Collected:", collected)