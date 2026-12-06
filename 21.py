r, s = map(int, input().split())

n = int(input())

a = []

for i in range(r):
    row = []

    for j in range(s):
        row.append('.')

    a.append(row)

for i in range(n):

    b = input().split()

    if b[0] == "BOOK":

        row = ord(b[1]) - 65
        seat = int(b[2]) - 1
        count = int(b[3])

        if seat + count > s:
            print("FAILED")

        else:
            flag = 1

            for j in range(seat, seat + count):
                if a[row][j] == 'X':
                    flag = 0

            if flag == 1:

                for j in range(seat, seat + count):
                    a[row][j] = 'X'

                print("BOOKED", b[1] + str(seat+1),
                      "to", b[1] + str(seat+count))

            else:
                print("FAILED")

    else:

        count = int(b[1])
        flag = 0

        for i in range(r):

            for j in range(s-count+1):

                free = 1

                for k in range(j, j+count):

                    if a[i][k] == 'X':
                        free = 0

                if free == 1 and flag == 0:

                    for k in range(j, j+count):
                        a[i][k] = 'X'

                    print("BEST", chr(65+i) + str(j+1),
                          "to", chr(65+i) + str(j+count))

                    flag = 1
                    break

            if flag == 1:
                break

        if flag == 0:
            print("HOUSEFULL")

for i in range(r):
    print(chr(65+i), ''.join(a[i]))