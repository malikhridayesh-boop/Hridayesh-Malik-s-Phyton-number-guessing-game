import random
secret = random.randint(1, 50)
attempts = 0
max_attempts = 5
print("I am thinking of a number between 1 and 50.")
print("You have 5 attempts to guess it!\n")
while attempts < max_attempts:
    guess = int(input("Enter your guess: "))
    attempts += 1
    if guess == secret:
        print(f"Congratulations! You guessed the secret number {secret} in {attempts} attempt(s)!")
        break
    difference = abs(guess - secret)
    if difference >= 15:
        print("Not even close!")
    elif difference >= 10:
        print("Not near!")
    elif difference >= 5:
        print("Near")
    else:
        print("Very Near!")
    remaining_lives = max_attempts - attempts
    hearts = ""
    for i in range(remaining_lives):
        hearts += "❤️"
    print(f"Remaining lives: {hearts}\n")
if attempts == max_attempts and guess != secret:
    print(" You ran out of attempts!")
    print(f"The secret number was: {secret}")
