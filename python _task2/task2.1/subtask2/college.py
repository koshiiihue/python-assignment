marks = int(input("Enter your marks: "))
age = int(input("Enter your age: "))

if marks >= 60:
    if age >= 17:
        print("Eligible for College Admission")
    else:
        print("Age criteria not satisfied")
else:
    print("Marks criteria not satisfied")