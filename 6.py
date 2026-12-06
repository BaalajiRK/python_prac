s = input()

keys = {
    'abc': '2',
    'def': '3',
    'ghi': '4',
    'jkl': '5',
    'mno': '6',
    'pqrs': '7',
    'tuv': '8',
    'wxyz': '9'
}

d = {}
k = {}

for group in keys:
    for i in range(len(group)):
        d[group[i]] = keys[group] * (i + 1)
        k[group[i]] = keys[group]

a = []
total = 0
prev = ''

for i in s:
    if i == ' ':
        a.append('0')
        total = total + 1
        prev = '0'
    else:
        a.append(d[i])
        total = total + len(d[i])

        if prev != '' and prev == k[i]:
            total = total + 2

        prev = k[i]

print(*a)
print(total)