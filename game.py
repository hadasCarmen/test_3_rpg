from random import randint
from core.player import Player
from core.player import Healer
from random import choice
from core.orc import Orc
from core.goblin import Goblin
from random import sample
class Game:
    
    
    def start(self):
        pass
    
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
            first=self.monster
            second=self.player
        else:
            first=self.player
            second=self.monster
        while True:
            first_throw=self.roll_dice(20)+first.speed
            if first_throw>second.armor_rating:
                damge=self.roll_dice(6)+first.power
                if first.name=="gobli" or first.name=="orci" :
                  damge=first.attack(damge,first.weapon)
                else:      
                    damge=first.attack(damge)
                if second.name=="gobli":
                        if second.run_away():
                            runi=randint(1,3)
                            if runi>1:
                                second.hp-=damge
                else:
                    second.hp-=damge
                if second.hp<=0:
                    winner=first.name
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
                if first.name=="gobli":
                        if first.run_away():
                            runi=randint(1,3)
                            if runi>1:
                                first.hp-=damge
                else:
                    first.hp-=damge
                if first.hp<=0:
                    winner=second.name
                    print(f"{second.name} won")
                    print(first.name,first.hp)
                    print(second.name,second.hp)
                    return
            print(first.name,first.hp)
            print(second.name,second.hp)
            return winner
            


    def create_board(self):
        arr=[]
        for i in range(8):
            arr1=[]
            for j in range(8):
                arr1.append(None)
            arr.append(arr1)
        for i in range (8):    
            location=randint(0,7)
            choice1=choice["Goblin","Orc"]
            if choice1=="Goblin":
                monster=Goblin()
            else:
                monster=Orc()
            arr[i][location]=monster
        self.board=arr
    
    
    