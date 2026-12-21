import random

def line():
    print("=" * 14)

def show_menu():
    line()
    print("1. Roll a dice")
    print("2. Flip a coin")
    print("3. Quit")
    line()

def roll_dice():
    print(f"You rolled a {random.randint(1, 6)}")

def flip_coin():
    coin_side = ["Heads", "Tails"]
    print(random.choice(coin_side))

show_menu()
pick = input("Your choice: ").strip()

while pick != "3":
    if pick == "1":
        roll_dice()
    elif pick == "2":
        flip_coin()
    else:
        print("Unknown choice.")
    show_menu()
    pick = input("Your choice: ").strip()
print("Goodbye!")