import random
from utils import computer_game_elements

def computer_turn():
    # Randomly selects one: 'stone', 'paper', or 'scissors'
    choice = random.choice(computer_game_elements)
    return choice