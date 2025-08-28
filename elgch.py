score = int(input("Enter your score percentage: "))

if score >= 70:
    name = input("Enter your Name: ")
    age = int(input("Enter your Age: "))
    print(f"{name}, you are eligible")
else:
    print("You are not eligible")