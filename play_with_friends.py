from utils import game_score
from player_turn import get_turn1, get_turn2

def play_with_friends():
    print("\n" + "="*50)
    print("      STONE, PAPER, SCISSORS: FRIENDS MODE      ")
    print("="*50)

    p1_name = input("\nEnter name of Player 1: ")
    p2_name = input("Enter name of Player 2: ")

    game_score["player1"] = 0
    game_score["player2"] = 0
    game_round = 1

    while True:
        print(f"\n--- ROUND {game_round} ---")
        
        move1 = get_turn1(p1_name)
        move2 = get_turn2(p2_name)

        print(f"\nREVEAL: {p1_name} picked [{move1}] ; {p2_name} picked [{move2}]")

        if move1 == move2:
            print(f">> Round {game_round} is a TIE!")
        elif ((move1 == "stone" and move2 == "scissors") or
              (move1 == "paper" and move2 == "stone") or
              (move1 == "scissors" and move2 == "paper")):
            print(f">>  {p1_name} wins this round!")
            game_score["player1"] += 1
        else:
            print(f">>  {p2_name} wins this round!")
            game_score["player2"] += 1

        '''LOGIC OF TIE GAME!'''
        s1 = game_score["player1"]
        s2 = game_score["player2"]

        if (s1 >= 2 or s2 >= 2) and s1 != s2:
            break
        else:
            if game_round >= 3 and s1 == s2:
                print("\n SUDDEN DEATH! Next point wins the game! ")
            game_round += 1