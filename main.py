from play_with_computer import play_with_computer
from play_with_friends import play_with_friends
from result import friends_mode_result, computer_mode_result

def game():
    while True:
        print("\n" + "-"*30)
        print("      Welcome To The Stone Paper Scissors      ")
        print("-"*30)

        print("\nPlease Select the game mode:")
        print("1. Play with Computer")
        print("2. Play With Friends")
        print("3. Exit")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            
            play_with_computer()
            
            computer_mode_result()

        elif choice == "2":
            
            play_with_friends()
            
            friends_mode_result()

        elif choice == "3":
            print("\nThanks for playing! Goodbye! ")
            break  

        else:
            print("\n Invalid choice! Please enter 1, 2, or 3.")


    game()