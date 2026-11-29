class Warrior:
    def __init__(self, health = 50, attack = 5):
        self.health = health
        self.attack = attack
        if health > 0:
            self.is_alive = True
        else:
            self.is_alive = False
    
    def __str__(self):
        return f"Health: {self.health}, Attack: {self.attack}, Is alive: {self.is_alive}"    


class Knight(Warrior):
    def __init__(self, health = 50, attack = 7):
        super().__init__(health, attack)
        

Gyorgy = Warrior()
Ildiko = Knight()
print(Gyorgy)
print(Ildiko)