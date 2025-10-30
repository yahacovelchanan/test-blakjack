def ask_player_action():
    hit="H"
    stop="S"
    user_selection=str(input("""
                             if you wont play press 'H'
                             if you dont play press 'S'
                             """))
    if user_selection!=stop and user_selection!=hit:
        print("press or 'H' or 's'!")
    while user_selection!=stop and user_selection!=hit:
        user_selection=str(input("""
                             if you wont play press 'H'
                             if you dont play press 'S'
                             """))
        if user_selection==hit:
            return "H"
        if user_selection==stop:
            return "S" 
    if user_selection==hit:
            return "H"
    if user_selection==stop:
            return "S"