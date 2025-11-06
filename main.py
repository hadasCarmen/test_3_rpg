from game import Game




if __name__=="__main__":
    game=Game()
    choose_user=game.show_menu()
    while choose_user!= "f" and choose_user != "n":
        choose_user=game.show_menu()
    if choose_user=="f":
        print("lets fight")
        player1=game.create_player()
        monster1=game.choose_random_monster()
        game.battle(player1,monster1)
    elif choose_user=="n":
        print("cowerd.the game is over")
