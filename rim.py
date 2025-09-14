import random

def play():
    choices = ["rock", "paper", "scissors"]
    input_map = {'r': 'rock', 'p': 'paper', 's': 'scissors'}
    user_score = 0
    comp_score = 0
    round_num = 1

    print("🎮 Welcome to Rock-Paper-Scissors!")
    print("Type 'rock', 'paper', or 'scissors' to play.")
    print("You can also type 'r', 'p', or 's' as shortcuts.")
    print("Type 'q' to quit the game anytime.\n")

    while True:
        print(f"--- Round {round_num} ---")
        player_input = input("Your move (rock/paper/scissors or r/p/s, 'q' to quit): ").strip().lower()

        if player_input == 'q':
            print("\n👋 Thanks for playing!")
            print(f"🏁 Final Score - You: {user_score} | Computer: {comp_score}")
            break

        # Convert short input to full word if possible
        player = input_map.get(player_input, player_input)

        if player not in choices:
            print("❌ Invalid choice. Please enter 'rock', 'paper', or 'scissors'.\n")
            continue

        comp = random.choice(choices)
        print(f"🤖 Computer chose: {comp}")

        if player == comp:
            print("🔄 It's a tie!")
        elif (player, comp) in [("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")]:
            print("✅ You win this round!")
            user_score += 1
        else:
            print("❌ Computer wins this round!")
            comp_score += 1

        print(f"🧮 Score - You: {user_score} | Computer: {comp_score}\n")
        round_num += 1

if __name__ == "__main__":
    play()
