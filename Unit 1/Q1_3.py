# Name: Shashank Yadav
# Roll Number: RU-25-11338
# Unit: 1
# Question: 1.3

students = ()
for i in range(int(input("Number of students: "))):
    roll = input("Roll: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Subject {j+1}: ")) for j in range(4))
    students += ((roll, name, marks),)
if students:
    ranked = sorted(students, key=lambda s: sum(s[2]), reverse=True)
    for roll, name, marks in ranked:
        p = sum(marks)/4
        grade = next(g for cutoff,g in [(90,'A'),(75,'B'),(60,'C'),(40,'D'),(0,'F')] if p>=cutoff)
        print(f"{roll} {name}: {sum(marks):.2f}, {p:.2f}%, {grade}")
    print("Topper:", ranked[0][1], "Lowest:", ranked[-1][1])
    print("Subject averages:", tuple(sum(s[2][j] for s in students)/len(students) for j in range(4)))
    print("Passed all:", sum(min(s[2])>=40 for s in students))
    print("Ranked names:", tuple(s[1] for s in ranked))
