import random
rps = ["ROCK", "PAPER", "SCISSORS"]

class color:
    GREEN = '\033[92m'
    RED = '\033[91m'
    PURPLE = '\033[95m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'



END = '\033[0m'
BOLD = '\033[1m'

running = True
print(color.YELLOW, "ROCK", END, color.BLUE, "PAPER", END, color.RED, "SCISSORS", END)
print(color.PURPLE, "CHOOSE YOUR FIGHTER (IN CAPS)", END)

while running:
    computer = random.choice(rps)
    fighter = input("Put your choice here: ")

    print(f"Computer: {computer}")
    if fighter == "ROCK":
        if computer == "PAPER":
            print(color.RED, "Oof...", "You lose", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False

        elif computer == "SCISSORS":
            print(color.GREEN, "Damn! You win", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False

        else:
            print(color.BLUE, "TIE!!!", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False

    elif fighter == "PAPER":
        if computer == "SCISSORS":
            print(color.RED, "Oof...", "You lose", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False


        elif computer == "ROCK":
            print(color.GREEN, "Damn! You win", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False


        else:
            print(color.BLUE, "TIE!!!", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False


    elif fighter == "SCISSORS":
        if computer == "ROCK":
            print(color.RED, "Oof...", "You lose", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False


        elif computer == "PAPER":
            print(color.GREEN, "Damn! You win", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False



        else:
            print(color.BLUE, "TIE!!!", END)
            Continue = input("Do you want to play again? (Yes/No): ")
            if not Continue == "Yes":
                running = False

print(color.GREEN, "Nice Game! GG! Well played!", END)