from core.orc import Orc
from random import randint
from random import choice
class Goblin(Orc):
    def __init__(self, name="gobli", hp=20, type="goblin", speed=randint(5,10), power=randint(5,10), armor_rating=1,weapon=choice(["nife","sword","ax"])):
        super().__init__(name, hp, type, speed, power, armor_rating, weapon)


    def run_away(self):
        if self.hp<10:
            return True
        else:
            return False
