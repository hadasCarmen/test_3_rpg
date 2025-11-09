from random import randint
from core.player import Player
from core.player import Healer
from random import choice
from core.orc import Orc
from core.goblin import Goblin
from core.boss import Boss
class Game:
    
    
    def start(self):
        choose_user=self.show_menu()
        while choose_user!= "f" and choose_user != "n":
            choose_user=self.show_menu()
        if choose_user=="f":
            print("lets fight")
            player1=self.create_player()
            monster1=self.choose_random_monster()
            self.battle(player1,monster1)
        elif choose_user=="n":
            print("cowerd.the game is over")
        
    def show_menu(self):
        choose_user=input("choose f to fight or n to escape")
        return choose_user
    
    def create_player(self):
        choose_gamer=choice(["Player","Healer"])
        if choose_gamer=="Player":
            player1=Player("elazar")
        else:
            player1=Healer("hadas")
        self.player=player1
        return player1
    # player=create_player()
    
    def roll_dice(self,sides):
        return randint(1,sides)
    
    def choose_random_monster(self):
        choose_monster=choice(["Orc","Goblin"])
        if choose_monster=="Orc":
            monster1=Orc()
        else:
            monster1=Goblin()
        self.monster=monster1
        return monster1
    # monster=choose_random_monster()
    
    def create_board(self):
        
        arr1=[]
        for j in range(8):
            arr1.append(None)
        for i in range (7):    
            choice1=choice(["Goblin","Orc"])
            if choice1=="Goblin":
                monster=Goblin()
            else:
                monster=Orc()
            arr1[i]=monster
        arr1[7]=Boss()
        self.board=arr1

        
    def battle(self,player,monster):
        
        self.create_board()
        room_monster=self.board
        for i in range(len(room_monster)):
    
            first_player=randint(1,6)
            first_monster=randint(1,6)
            if first_monster>first_player:
                first=room_monster[i]
                second=player
            else:
                first=player
                second=room_monster[i]
            while True:
                first_throw=self.roll_dice(20)+first.speed
                if first_throw>second.armor_rating:
                    damge=self.roll_dice(6)+first.power
                    if first.name=="gobli" or first.name=="orci" or first.name=="bos":
                        damge=first.attack(damge,first.weapon)
                    else:
                        damge=first.attack(damge)
                    if first.name=="bos":
                        if first.hp<=11:
                            first.heal()
                        else:
                            second.hp-=damge
                    else:
                        second.hp-=damge
                    if second.hp<=0:
                        print(f"{first.name} won")
                        print(first.name,first.hp)
                        print(second.name,second.hp)
                        if second.name!="gobli" and second.name!="orci":
                            print("monster keel the player")
                            return
                        if i!=7:
                            print("you can move to the next room")
                        else:
                            print("you beet the maze")
                            return
                second_throw=self.roll_dice(20)+second.speed
                if second_throw>first.armor_rating:
                    damge=self.roll_dice(6)+second.power
                    if second.name=="gobli" or second.name=="orci" or second.name=="bos":
                        damge=second.attack(damge,second.weapon)
                    else:
                        damge=second.attack(damge)
                    if second.name=="bos":
                        if second.hp<=11:
                            second.heal()
                        else:
                            first.hp-=damge
                    else:
                        first.hp-=damge
                    if first.hp<=0:
                        print(f"{second.name} won")
                        print(first.name,first.hp)
                        print(second.name,second.hp)
                        if first.name!="gobli" and first.name!="orci":
                            print("monster keel the player")
                            return
                        if i!=7:
                            print("you can move to the next room")
                        else:
                            print("you beet the maze")
                            return
                print(first.name,first.hp)
                print(second.name,second.hp)



    
    