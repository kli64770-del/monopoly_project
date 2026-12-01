from data import board,players
import random

from validation import valid_active,valid_name

def create_player():
    player = {"name": valid_name(),"balance":1500,"place":0}
    players.append(player)
    print(f"player: {player["name"]} created")
    return player


def create_dice():
    dice1 = random.randint(1,6)
    dice2 = random.randint(1,6)
    return dice1 , dice2

def start(player):
    player["balance"] += 200
    print("you have 200 more money!")

def change_place(player):
    print(f"{player["name"]}'s turn |balance: {player["balance"]}")
    input("please prees enter to roll")
    base = 24
    dice1,dice2 = create_dice()

    place = player["place"] + dice1 + dice2
    print(f"Dice:{dice1} + {dice2}: {dice1+dice2}| you landed in {board[player["place"]-1]["name"]}")
    if place > base:
        place -= base
        start(player)
    player["place"] = place

def tax(player,new_place):
    player["balance"] -= new_place["amount"]
    print(f"You were charged tax: {new_place["amount"]}")

def buy_property(player,new_place):
    if player["balance"]>= new_place["price"]:
        print(f"""
buy {new_place["name"]} for {new_place["price"]}? [y/n]
""")
        user_choise = valid_active()
        if user_choise:
            player["balance"] -= new_place["price"]
            print(f"{player["name"]} bought the {new_place["name"]}!")
            board[player["place"]-1]["owner"] = player["name"]
        
    else:print("you have not money for buy this property.")
    


def rent_property(player,new_place):
    player["balance"] -= new_place["rent"]
    for i in players:
        if i["name"] == new_place["owner"]:
            i["balance"] += new_place["rent"]
            print(f"{player["name"]} paid {i["name"]} {new_place["rent"]} NIS in rent.")


def player_turn(player):
    
    change_place(player)
    new_place = board[player["place"]-1]

    if new_place["type"] == "property" and new_place ["owner"] == None :
        active = buy_property(player,new_place)

    elif new_place["type"] == "property" and new_place ["owner"] != None and new_place["owner"] != player["name"]:
        active = rent_property(player,new_place)

    elif new_place["type"] == "tax":
        tax(player,new_place)

def check_balance(player):
    return player["balance"] >= 0

    
def show_players_balance(player1,player2):
    print(f"""
balance: {player1["name"]}: {player1["balance"]}|{player2["name"]}: {player2["balance"]}
""")


# === Monopoly ===
# Noa's turn | Balance: 1500 NIS
# Press Enter to roll
# Dice: 1 + 2 = 3 | Landed on: Tiberias
# Buy Tiberias for 100 NIS? [y/n]: y
# Noa bought Tiberias.
# Balances: Noa 1400 NIS | Daniel 1500 NIS

# Daniel's turn | Balance: 1500 NIS
# Press Enter to roll
# Dice: 2 + 1 = 3 | Landed on: Tiberias
# Daniel paid Noa 25 NIS in rent.
# Balances: Noa 1425 NIS | Daniel 1475 NIS
