import random

print("Guess the Number Game!")
secret = random.randint(1, 10)

while True:
    guess = int(input("Guess a number (1–10): "))
    if guess == secret:
        print("🎉 Correct! You win!")
        break
    elif guess < secret:
        print("Too small! Try again.")
    else:
        print("Too big! Try again.")