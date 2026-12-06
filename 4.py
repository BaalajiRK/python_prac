date = input().split("/")
day = int(date[0])
month = int(date[1])
months = [31, 28, 31, 30, 31, 30,
          31, 31, 30, 31, 30, 31]
weekdays = ["Thursday", "Friday", "Saturday",
            "Sunday", "Monday", "Tuesday", "Wednesday"]
if month < 1 or month > 12:
    print("Invalid Date")
elif day < 1 or day > months[month-1]:
    print("Invalid Date")
else:
    day_no = day

    for i in range(month-1):
        day_no = day_no + months[i]

    index = (day_no - 1) % 7
    weekday = weekdays[index]
    if weekday == "Saturday" or weekday == "Sunday":
        print(weekday, "Day", day_no, "Holiday")

    else:
        print(weekday, "Day", day_no, "Working")