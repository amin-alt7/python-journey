import random

possible_moves = ["rock", "paper", "scissors"]
player_move = input("Your move (rock, paper, scissors, quit): ").strip().lower()

turns = 0
win = 0
tie = 0
lose = 0

while player_move != "quit":
    computer_move = random.choice(possible_moves)
    if player_move in possible_moves:
        print(f"Computer: {computer_move}")
        turns += 1
        if player_move == computer_move:
            print("Draw!")
            tie += 1
        elif (player_move == "rock" and computer_move == "scissors") or (player_move == "paper" and computer_move == "rock") or ((player_move == "scissors" and computer_move == "paper")):
            print("You win this round!")
            win += 1
        else:
            print("Computer wins this round!")
            lose += 1
    else:
        print("That is not a move.")

    player_move = input("Your move (rock, paper, scissors, quit): ").strip().lower()

    
print(f"Rounds: {turns}")
print(f"You: {win}")
print(f"Computer: {lose}")
print(f"Draws: {tie}")

result = win - lose
if result == 0:
    print(f"Result: It's a tie!")
elif result > 0:
    print(f"Result: You win the game!")
else:
    print("Result: Computer wins the game!")