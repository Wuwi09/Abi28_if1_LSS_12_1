import random

LevelProKill = 10
RaumAnzahl = 10
GegnerChance = 0.6

class Charakter:
    def __init__(self, leben, stearke, level):
        self.leben = leben
        self.stearke = stearke
        self.level = level

    def angreifen(self, ziel):
        ziel.leben -= self.stearke


class Spieler(Charakter):
    def __init__(self, leben, stearke, level, inventar, hand):
        super().__init__(leben, stearke, level)
        self.inventar = inventar
        self.hand = hand

    def inventarAnzeigen(self):
        print(self.inventar)

    def handAendern(self, slot):
        self.hand = self.inventar[slot - 1]


class Gegner(Charakter):
    def __init__(self, leben, stearke, level, loot):
        super().__init__(leben, stearke, level)
        self.loot = loot


class Waffe:
    def __init__(self, power, name):
        self.power = power
        self.name = name

    def __str__(self):
        return str(self.name) + "(Power " + str(self.power) + ")"

class Raum:
    def __init__(self,HatGegner):
        self.HatGegner = HatGegner