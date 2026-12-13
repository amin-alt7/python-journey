import random
secret_number = random.randint(1, 100)
guess_number = int(input("Guess the number (1-100): "))
guess_count = 1

while secret_number != guess_number:
    if guess_number > secret_number:
        print("Too high")
    else:
        print("Too low")
    guess_count += 1
    guess_number = int(input("Guess the number (1-100): "))
if guess_count != 1:
    guess_word = "guesses."
else:
    guess_word = "guess."
print(f"Correct! You got it in {guess_count} {guess_word}")