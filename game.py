from random import randint
from core.player import Player
from core.player import Healer
from random import choice
from core.orc import Orc
from core.goblin import Goblin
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
    def battle(self,player,monster):
        first_player=randint(1,6)
        first_monster=randint(1,6)
        if first_monster>first_player:
            first=monster
            second=player
        else:
            first=player
            second=monster
        while True:
            first_throw=self.roll_dice(20)+first.speed
            if first_throw>second.armor_rating:
                damge=self.roll_dice(6)+first.power
                if first.name=="gobli" or first.name=="orci" :
                  damge=first.attack(damge,first.weapon)
                else:
                    damge=first.attack(damge)
                second.hp-=damge
                if second.hp<=0:
                    print(f"{first.name} won")
                    print(first.name,first.hp)
                    print(second.name,second.hp)
                    return
            second_throw=self.roll_dice(20)+second.speed
            if second_throw>first.armor_rating:
                damge=self.roll_dice(6)+second.power
                if second.name=="gobli" or second.name=="orci":
                    damge=second.attack(damge,second.weapon)
                else:
                    damge= second.attack(damge)
                first.hp-=damge
                if first.hp<=0:
                    print(f"{second.name} won")
                    print(first.name,first.hp)
                    print(second.name,second.hp)
                    return
            print(first.name,first.hp)
            print(second.name,second.hp)


            
    
    