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
        game.create_board()
        game.board[0][0]=player1
        for i in range(8):
            for j in range(8):
                if game.board!=None:
                    move_on=game.battle(player1,monster1)
                    if move_on!="elazar" and move_on!="hadas":
                        print("not finish all game")
                    break
            if move_on!="elazar" and move_on!="hadas":
                    print("not finish all game")
                    break
        print("you finish the game")
                        
    elif choose_user=="n":
        print("cowerd.the game is over")
