from core.player import Player_basic
from random import choice
from random import randint
class Orc(Player_basic):
    def __init__(self, name="orci", hp=50,type="orc", speed=randint(0,5), power=randint(10,15), armor_rating=randint(2,8),weapon=choice(["nife","sword","ax"])):
        super().__init__(name, hp, speed, power, armor_rating)
        self.type=type
        self.weapon=weapon
        
    
    def speak(self):
        print(f"the monster {self.name} is {self.type}")
    
    def attack(self,damge,weapon):
        if weapon=="nife":            
            damge*=0.5
        elif weapon=="ax":             
            damge*=1.5
        return damge
        
# orc=Orc(name="orc",hp=50,type="orc",speed=10,power=30,armor_rating=4,weapon="lochem")
# print(orc)