class spieler:
    def __init__(self,leben,stearke,inventar,hand,level):
        self.health=leben
        self.power=stearke
        self.invetory=inventar
        self.hand=hand
        self.level=level

    def inventarAnzeigen(self):
        print(self.inventar)

    def handAendern(self,slot):
        hand=self.inventar[slot-1]

    def angreifen(self):
        gegner.health-=self.power
    

class gegner:
    def __init__(self,leben,stearke,loot):
        self.loot=loot
        self.health=leben
        self.power=stearke

    def angreifen(self):
        spieler.health-=self.power

class waffe:
    def __init__(self):
        self.power=self.power