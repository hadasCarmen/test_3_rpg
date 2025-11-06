from abc import ABC
from abc import abstractmethod
from random import randint
class Player_basic(ABC):
    def __init__(self,name:str,hp:int,speed,power,armor_rating):
        self.name=name
        self.hp=hp
        self.speed=speed
        self.power=power
        self.armor_rating=armor_rating
    
    @abstractmethod
    def speak(self):
        pass

    @abstractmethod
    def attack(self):
        pass

class Player(Player_basic):
    def __init__(self, name, hp=50, speed=randint(5,10), power=randint(7,12), armor_rating=randint(5,15),profession="fighter"):
        super().__init__(name, hp, speed, power, armor_rating)
        self.profession=profession

    def speak(self):
        print(self.name)
    
    def attack(self,damge):
        return damge
    
# player=Player(name="elazar",hp=50,speed=10,power=30,armor_rating=4,profession="lochem")
# print( player)
class Healer(Player):
    def __init__(self, name, hp=60, speed=randint(5, 10), power=randint(5, 10), armor_rating=randint(5, 15), profession="healer"):
        super().__init__(name, hp, speed, power, armor_rating, profession)
        