import random
from art import logo

def choose_difficulty():
    level_of_difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if level_of_difficulty == "easy":
        number_of_attempts = 10
        return number_of_attempts
    elif level_of_difficulty == "hard":
        number_of_attempts = 5
        return number_of_attempts
    else:
        return "Invalid difficulty"

def guess_the_number():
    guess = int(input("Make a guess: "))
    return guess

def compare (s_number, g_number):
    if s_number == g_number:
        return "Correct number"
    elif s_number > g_number:
        return "Too low"
    else:
        return "Too high"


print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = choose_difficulty()
while attempts > 0:
   print(f"You have {attempts} attempts remaining to guess the number.")
   guessed_number = guess_the_number()
   result = (compare(secret_number, guessed_number))
   if result == "Correct number":
       attempts = 0
       print(f"You guessed the {result}. You win!")
   else:
       attempts -= 1
       if attempts == 0:
           print("You ran out of attempts. You lost!")
       else:
           print(result)
           print("Guess again.")
