import random
import time

def play_game():
    print("Welcome to the Number Guessing Game!")
    time.sleep(1)
    print("I have chosen a number between 1 and 100. Can you guess it?")
    time.sleep(1)

    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 5

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue
        
        attempts += 1

        if guess == secret:
            print(f"🎉 Congratulations! You guessed it correctly in {attempts} attempts!")
            break
        elif guess < secret:
            print("Try a higher number ⬆️")
        else:
            print("Try a lower number ⬇️")

        print(f"Remaining attempts: {max_attempts - attempts}")

    if attempts == max_attempts and guess != secret:
        print(f"😢 Sorry, you've used all your attempts. The number was {secret}")

    # Replay option
    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again in ("yes", "y"):
        print("\nRestarting the game...\n")
        time.sleep(1)
        play_game()
    else:
        print("Thanks for playing! 👋")

# Start game
play_game()
