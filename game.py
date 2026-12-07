import random

LevelProKill = 10
RaumAnzahl = 10
GegnerChance = 0.6

class Charakter:
    def __init__(self, leben, staerke, level):
        self.leben = leben
        self.staerke = staerke
        self.level = level

    def angreifen(self, ziel):                                              #Angreifen     
        ziel.leben -= self.staerke


class Spieler(Charakter):
    def __init__(self, leben, staerke, level, inventar, hand):
        super().__init__(leben, staerke, level)
        self.inventar = inventar
        self.hand = hand

    def inventarAnzeigen(self):
        Index = 1
        for item in self.inventar:                                          #Geht als Schleife durch alle Items in der List 
            Ausgabe = ""
            if item is self.hand:
                Ausgabe = " <- in der Hand"                                #Zeigt an welches Item in der Hand ist
            print("  " + str(Index) + ": " + str(item) + Ausgabe)
            Index += 1

    def handAendern(self, slot):
        self.hand = self.inventar[slot - 1]

    def levelErhoehen(self):                                                #Leben und Stärke sind abhängig vom Spieler Level und werden bei Level aufstieg auf den korrekten Wert gesetzt
        self.level += LevelProKill
        self.leben = LebenFuerLevel(self.level)                             #volle Heilung
        self.staerke = StaerkeFuerLevel(self.level)


class Gegner(Charakter):
    def __init__(self, leben, staerke, level, loot):
        super().__init__(leben, staerke, level)
        self.loot = loot


class Waffe:
    def __init__(self, power, name):
        self.power = power
        self.name = name

    def __str__(self):                                                      #__str__ ist wie __init__ ein von python definierte Funktion die kontorliert was passiert wenn man ein Objekt printed. Hier: 'Name' (Power 'Power') z.B. Schwert (Power 10)
        return str(self.name) + " (Power " + str(self.power) + ")"

class Raum:
    def __init__(self,HatGegner,Gegner):
        self.HatGegner = HatGegner
        self.Gegner = Gegner

    def karte_erzeugen(self):
        Raeume = []
        for _ in range(RaumAnzahl):
            HatGegner = random.random() < GegnerChance                      
            #Wahr oder Falsch(Boolschere Wert) mit Wahr wenn die zufällige Zahl zwischen 0 und 1 kleiner als die gegener Chance ist
            Raeume.append(Raum(HatGegner, None))                                  #Erzeugt ein Objekt der Klasse Raum das entweder einen Gegner hat oder nicht
        return Raeume

def LebenFuerLevel(level):                                                  #Leicht Änderbar wie viele Leben der Spieler hat je nach dem was sein Level ist
    return 50 + level * 10

def StaerkeFuerLevel(level):                                                #Gleich wie oben nur für Stärke
    return 5 + level * 2

