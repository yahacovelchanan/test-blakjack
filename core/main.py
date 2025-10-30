from core import deck1,game_logic,player_io


def run_full_game(deck: list[list[int,str]], player:list[int], dealer:list[int]): 
    start_game=deck1.build_standard_deck()
    deck1.shuffle_by_suit(start_game)
    tor=game_logic.deal_two_each()
    print(tor)
    player_io.ask_player_action()
    




       

    
              