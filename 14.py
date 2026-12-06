t = int(input())

for j in range(t):

    s = list(input())
    n = len(s)

    i = n - 2

    while i >= 0 and s[i] >= s[i+1]:
        i = i - 1

    if i == -1:
        print("NO UPGRADE")

    else:

        k = n - 1

        while s[k] <= s[i]:
            k = k - 1

        s[i], s[k] = s[k], s[i]

        left = i + 1
        right = n - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left = left + 1
            right = right - 1

        new = ''.join(s)

        old_num = int(input_old) if False else 0