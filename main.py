from game_functions import create_dice,create_player,player_turn,start,buy_property,rent_property,check_balance,start,tax,change_place,show_players_balance,check_balance
from data import board,players
from validation import valid_active,valid_name

def main():
    player1 = create_player()
    player2 = create_player()
    print(f"""
    ====== monopoly  =====""")
    

    is_finish = False
    while not is_finish:
        
        player_turn(player1)
        show_players_balance(player1,player2)
        no_balance = check_balance(player1)
        if not no_balance:
            return f"""
            GameOver:
    {player1["name"]} failed """

        player_turn(player2)
        show_players_balance(player1,player2)
        no_balance = check_balance(player2)
        if not no_balance:
            return f"""
            GameOver:
    {player2["name"]} failed """

print(main())


