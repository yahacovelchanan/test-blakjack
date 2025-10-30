def build_standard_deck():
    ranks=[]
    for i in range(+1,15):
        ranks.append([i,"h"])
        ranks.append([i,"c"])
        ranks.append([i,"d"])
        ranks.append([i,"s"])
    return ranks
    
    
    
           
            
            
def shuffle_by_suit(deck: list[list[int,str]], swaps: int = 5000):
    
                