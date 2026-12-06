a = input().split()
balls = 0
over_runs = 0
total = 0
wickets = 0
over = 1
deliveries = 0
for i in a:

    deliveries = deliveries + 1

    if i == "Wd":
        over_runs = over_runs + 1
        total = total + 1

    elif i == "Nb":
        over_runs = over_runs + 1
        total = total + 1

    elif i == "W":
        wickets = wickets + 1
        balls = balls + 1

    else:
        runs = int(i)
        over_runs = over_runs + runs
        total = total + runs
        balls = balls + 1

    if balls == 6:

        print("Over", str(over) + ":", over_runs,
              "runs, Score", str(total) + "/" + str(wickets))

        over = over + 1
        balls = 0
        over_runs = 0
        deliveries = 0

if deliveries > 0:
    print("Over", str(over), "("+str(balls), "balls):",
          over_runs, "runs, Score", str(total) + "/" + str(wickets))