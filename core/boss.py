from core.orc import Orc
from random import randint
from random import choice
class Boss(Orc):
    def __init__(self):
        name="bos"
        hp=55
        type="orc"
        speed=randint(5,10)
        power=randint(15,20)
        armor_rating=randint(7,13)
        weapon=choice(["nife","sword","ax"])
        super().__init__(name, hp, type, speed, power, armor_rating, weapon)


    def heal(self):
        self.hp+=30