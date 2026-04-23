import getpass
from utils import *


def get_turn1(player1):
    while True:
        player1_turn = getpass.getpass(f"\n1. Stone\n2. Paper\n3. Scissors\n{player1} make your turn: \n").strip().lower()

        
        if player1_turn == "1":
            print(f"{player1}, your turn is noted.\n")

            print("-" * 30)

            return "stone"
        
        elif player1_turn == "2":
            print(f"{player1}, your turn is noted.\n")

            print("-" * 30)

            return "paper"
        
        elif player1_turn == "3":
            print(f"{player1}, your turn is noted.\n")

            print("-" * 30)

            return "scissors"
        
        elif player1_turn == "stone" or player1_turn == "paper" or player1_turn == "scissors":
            print(f"{player1}, your turn is noted.\n")

            print("-" * 30)

            return player1_turn
        
        else:
            print("Invalid Input! Make Sure You Write The Correct Spelling or Number!\n")

            print("-" * 30)
            print("\n")


def get_turn2(player2):
    while True:
        player2_turn = getpass.getpass(f"\n1. Stone\n2. Paper\n3. Scissors\n{player2} make your turn: \n").strip().lower()

        if player2_turn == "1":
            print(f"{player2}, your turn is noted.\n")

            print("-" * 30)

            return "stone"
        
        elif player2_turn == "2":
            print(f"{player2}, your turn is noted.\n")

            print("-" * 30)

            return "paper"
        
        elif player2_turn == "3":
            print(f"{player2}, your turn is noted.\n")

            print("-" * 30)

            return "scissors"
        
        elif player2_turn == "stone" or player2_turn == "paper" or player2_turn == "scissors":
            print(f"{player2}, your turn is noted.\n")

            print("-" * 30)

            return player2_turn
        
        else:
            print("Invalid Input! Make Sure You Write The Correct Spelling or Number!\n")

            print("-" * 30)
            print("\n") 


