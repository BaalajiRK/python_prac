n = int(input())

topper = ""
highest = -1

for i in range(n):

    a = input().split()

    name = a[0]
    marks = list(map(int, a[1:]))

    fail = 0
    index = -1

    for j in range(5):

        if marks[j] < 35:
            fail = fail + 1
            index = j

    grace = False

    if fail == 1 and marks[index] >= 30:
        marks[index] = 35
        grace = True
        result = "PASS"

    elif fail == 0:
        result = "PASS"

    else:
        result = "FAIL"

    total = 0

    for j in marks:
        total = total + j

    if grace:
        print(name + ":", "Total", total, "PASS (Grace)")
    else:
        print(name + ":", "Total", total, result)

    if result == "PASS":

        if total > highest:
            highest = total
            topper = name

if topper == "":
    print("Topper: none")
else:
    print("Topper:", topper)