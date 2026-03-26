score = int(input("Exam score: "))
attendance = int(input("Attendance (%): "))

if score < 50 or attendance < 60:
    print("Fail")
else:
    if score >= 90:
        print("A")
    elif score >= 75:
        print("B")
    else:
        print("C")