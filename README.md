# Number Guessing Game 
A simple Python number guessing game where the player tries to guess a randomly generated number between 1 and 100.

The player can choose between easy and hard difficulty, which determines how many attempts they have to guess the number.

## How it works
1. The computer randomly chooses a number between 1 and 100. 
2. The player chooses a difficulty: easy (10 attempts) or hard (5 attempts).
3. The player enters a guess. 
4. The program compares the guess with the secret number. 
5. The player is told whether their guess is too high, too low, or correct. 
6. Incorrect guesses reduce the number of attempts remaining. 
7. The game ends when the player guesses correctly or when runs out of attempts. 

## What I practised 
- Functions and return values 
- while loops
- if/elif/else statements
- User input and type conversion
- Random number generation with 'random.ranint()'
- Functions parameters
- Variables and state management 
- Comparing values 
- Breaking a problem into smaller functions
- Building a complete program from individual components 

## How I did it
I first broke the project down into smaller TODOs and created separate functions for choosing the difficulty, getting
the player's guess and comparing the numbers. 

I then combined these components into a complete game with a loop that tracks the player's remaining attempts and handles
both winning and losing conditions.

## Key Learning 
One of the main things I learned from this project was how to take individual pieces of logic and connect them together
into a complete working program. I also practised thinking about what each function should be responsible for instead of 
putting all of the logic into one block of code. 


