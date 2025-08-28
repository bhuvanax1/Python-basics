salary = int(input("Salary: "))
age = int(input("Age: "))

if salary >= 20000 and age <= 25:
    loan = int(input("Loan amount: "))

    if loan > 50000:
        print("Max loan amount is 50000")
    else:
        print("You are eligible")
else:
    print("You are not eligible")