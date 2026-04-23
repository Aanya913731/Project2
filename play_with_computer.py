'''

In this we will ask the computer to make random turn after that then user will make the turn.

'''

from player_turn import get_turn1
from computer_turn import computer_turn
from utils import *



def play_with_computer():
    print("\n" + "-"*65)
    print("-----   Welcome to Stone, Paper, Scissors Game (Computer Mode)   -----")
    print("-"*65)

    player1 = input("\nEnter your name: ")

    game_score["player1"] = 0
    game_score["computer"] = 0
    game_rounds = 0

    while True:
        print("\n" + "="*20)
        print(f"  ROUND {game_rounds}")
        print("="*20)

        player_turn = get_turn1(player1)
        computer_choice = computer_turn()

        print("\n" + "."*40)
        if player_turn == computer_choice:

            print(f"Computer chose: {computer_choice} ; and you chose: {player_turn}")

            print("\nIt's a tie")

            game_score["player1"] += 0
            game_score["computer"] += 0

        elif ((player_turn == "stone" and computer_choice == "scissors") or
                (player_turn == "paper" and computer_choice == "stone") or
                (player_turn == "scissors" and computer_choice == "paper")):
            
            print(f"Computer chose: {computer_choice} ; and you chose: {player_turn}")

            print(f"\n{player1} wins!")

            game_score["player1"] += 1
            game_score["computer"] += 0

        else:
            print(f"Computer chose: {computer_choice} ; and you chose: {player_turn}")
            
            print("\nComputer wins!")

            game_score["player1"] += 0
            game_score["computer"] += 1
        print("."*40)

        computer_points = game_score["computer"]
        user_points = game_score["player1"]

        if (user_points >= 2 or computer_points >= 2) and user_points != computer_points:
            print("\n" + "-"*65)
            break
        else:
            if game_rounds >= 3 and user_points == computer_points:
                print("\n TIE BREAKER! Next point wins! ")
            
            game_rounds += 1