from utils import game_score

def friends_mode_result():
    print("\n" + "*"*40)
    print("           FINAL MATCH RESULTS           ")
    print("*"*40)
    print(f"  Player 1: {game_score['player1']} points")
    print(f"  Player 2: {game_score['player2']} points")
    
    if game_score["player1"] > game_score["player2"]:
        print("\n OVERALL WINNER: PLAYER 1 ")
    else:
        print("\n OVERALL WINNER: PLAYER 2 ")
    print("*"*40 + "\n")

def computer_mode_result():
    print("\n" + "*"*40)
    print("          FINAL BATTLE RESULTS          ")
    print("*"*40)
    print(f"  You: {game_score['player1']} | Computer: {game_score['computer']}")
    
    if game_score["player1"] > game_score["computer"]:
        print("\n CONGRATULATIONS! You beat the AI! ")
    else:
        print("\n The Computer wins! Humanity is doomed. ")
    print("*"*40 + "\n")