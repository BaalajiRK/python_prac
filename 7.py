p = int(input())
n = int(input())

a = input().lower().split()

seen = []
longest = a[0]
lost = False

for i in range(n):

    word = a[i]
    reason = ''

    if len(word) < 3:
        reason = 'TOO SHORT'

    elif i > 0 and word[0] != a[i-1][-1]:
        reason = 'WRONG START'

    elif word in seen:
        reason = 'REPEATED'

    if reason != '':
        player = (i % p) + 1
        print("Player", player, "loses at turn", i+1, ":", reason)
        lost = True
        break

    seen.append(word)

    if len(word) > len(longest):
        longest = word

if lost == False:
    print("No one lost. Longest word:", longest)