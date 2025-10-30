def calculate_hand_value(hand: list[str,int]):
    "a"=1
    "2"=2
    "3"=3
    "4"=4
    "5"=5
    "6"=6
    "7"=7
    "8"=8
    "9"=9
    "10"=10
    "j"=10
    "q"=10
    "k"=10
    return hand
    
     
    
    
    
def deal_two_each(deck: list[list[int,str]], player:list[int], dealer:list[int]):
    player.append(deck[0])
    deck.pop(0)
    player.append(deck[0])
    deck.pop(0)
    dealer.append(deck[0])
    deck.pop(0)
    dealer.append(deck[0])
    deck.pop(0)
    print(f"""לך יש {sum(player)}
          ולדילר יש {sum(dealer)}""")
    
    
          
            
        
             
    
    
def dealer_play(deck: list[list[str,int]], dealer:list[int]):
    for i in deck:
        dealer.append(i)
        if dealer>21:
            print("השחקן ניצח והדילר הפסיד")
            return False
        if dealer>=17 and dealer<21:
            return True
            
        
             
    
    

    
    
        