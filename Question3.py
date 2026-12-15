
students = []
names = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter Student Details")

    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    dept = input("Enter Department: ")
    year = int(input("Enter Year of Study: "))

    student = [sid, name, age, dept, year]

    students.append(student)
    names.append(name)

    print("\nStudent Profile")
    print("Student ID:", sid)
    print("Student Name:", name)
    print("Age:", age)
    print("Department:", dept)
    print("Year of Study:", year)

    if age >= 17:
        print("Eligible for Admission")
    else:
        print("Not Eligible for Admission")

print("\nAll Registered Student Names:")
print(names)

print("Total Students Registered:", len(students))
