###########################   Rock Paper Scissors Game  #########################################3
import random 

print("Welcome to the Rock Paper Scissors Game")
print("INSTRUCTIONS:-")
print("You have three options to chosse form the Rock Papper & Scissors ")
print("1. Rock beats Scissors ")
print("2. Scissors beats Paper ")
print("3. Paper beats Rock ")

print("Enter your choice : Rock ,Paper , Scissors")

while True: # I used the while True loop to player play the game multiple times.

    player_choice = input("enter your choice:").lower() # I used lower() to make input case insensitive.
    if  player_choice not in ["rock", "paper", "scissors"]:
        print ("Invalid Choice! Please Try Again")
        continue


    computer_choice = random.choice(["rock","paper","scissors"])
    print(f"computer choice is { computer_choice}")

    if player_choice == computer_choice:
        print("Game is a tie!")

    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "scissors" and computer_choice == "paper") or \
         (player_choice == "paper" and computer_choice == "rock"):
        print("Hurray!!You won the Game!")

    else:
        print("Sorry! You lost the Game : Better luck next time!")
        
        # This line of code is used to ask the player if they want to play the game again.

    you_want_to_play_again = input("Do you Want to Play Again ? (Y/N):").lower()
    if you_want_to_play_again != "y":
        break

print("Thank you for playing this game!")

    


