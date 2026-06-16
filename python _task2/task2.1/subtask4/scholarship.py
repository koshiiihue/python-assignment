marks = int(input("Enter marks: "))
family_income = int(input("Enter family income: "))

if marks >= 85 and family_income <= 300000:
    print("Eligible for Scholarship")
else:
    print("Not Eligible for Scholarship")