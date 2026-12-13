import random

class Charakter:
    def __init__(self, leben, staerke, level):
        self.leben = leben
        self.staerke = staerke
        self.level = level

    def SchadenBerechnen(self):                                             #Berechnet den Schaden bei Charaketr nur die Stärke bei Spieler + Waffen Power
        criticalHit= random.random() < 0.1 
        if criticalHit:
            print("Der Gegner hat einen kritischen Treffer gelandet!")
            return round(self.staerke*(random.uniform(2, 2.5)),0)         #random.uniform gibt eine zufällige Zahl zwischen 1.5 und 2.0 zurück, damit der Schaden nicht immer gleich ist. Wird auf die nächste ganze zahl gerundet
        return round(self.staerke*(random.uniform(0.9, 1.1)),0)             #random.uniform gibt eine zufällige Zahl zwischen 0.8 und 1.2 zurück, damit der Schaden nicht immer gleich ist. Wird auf die nächste ganze zahl gerundet

        
    def angreifen(self, ziel):                                              #Angreifen     
        Schaden = self.SchadenBerechnen()
        ziel.leben -= Schaden
        return Schaden

class Spieler(Charakter):
    def __init__(self, leben, staerke, level, inventar, hand):
        super().__init__(leben, staerke, level)
        self.inventar = inventar
        self.hand = hand

    def inventarAnzeigen(self):
        Index = 1
        for item in self.inventar:                                                          #Geht als Schleife durch alle Items in der List 
            Ausgabe = ""
            if item is self.hand:
                Ausgabe = " <- in der Hand"                                                 #Zeigt an welches Item in der Hand ist
            print("  " + str(Index) + ": " + str(item) + Ausgabe)
            Index += 1

    def handAendern(self, slot):
        self.hand = self.inventar[slot - 1]

    def levelErhoehen(self):                                                                #Leben und Stärke sind abhängig vom Spieler Level und werden bei Level aufstieg auf den korrekten Wert gesetzt
        self.level += LevelProKill
        self.leben = LebenFuerLevel(self.level)                                             #volle Heilung
        self.staerke = StaerkeFuerLevel(self.level)

    def SchadenBerechnen(self):                                                             #Gleiche Methode wie oben nur + Waffen Power
        return round(self.staerke*(random.uniform(0.95, 1.2)) + self.hand.power,0)          #s.o. aber ein bisschen mwhr schaden als der Gegener im durchschnitt


class Gegner(Charakter):
    def __init__(self, leben, staerke, level, loot):
        super().__init__(leben, staerke, level)
        self.loot = loot


class Waffe:
    def __init__(self, power, name):
        self.power = power
        self.name = name

    def __str__(self):                                                                      #__str__ ist wie __init__ ein von python definierte Funktion die kontorliert was passiert wenn man ein Objekt printed. Hier: 'Name' (Power 'Power') z.B. Schwert (Power 10)
        return str(self.name) + " (Power " + str(self.power) + ")"

class Raum:
    def __init__(self,HatGegner,Gegner):
        self.HatGegner = HatGegner
        self.Gegner = Gegner

LevelProKill = 10
RaumAnzahl = 10
GegnerChance = 0.8

WaffenListe = ["Schwert", "Axt", "Dolch", "Speer"]

def LebenFuerLevel(level):                                                                  #Leicht Änderbar wie viele Leben der Spieler hat je nach dem was sein Level ist
    return 50 + level * 10

def StaerkeFuerLevel(level):                                                                #Gleich wie oben nur für Stärke
    return 5 + level * 2

def KarteErzeugen():
        Raeume = []
        for i in range(RaumAnzahl):                                                         #Wiederhohlt RaumAnzahl-mal
            if i == RaumAnzahl - 1:                                                         #Damit der letzte Raum immer eien Gegner hat
                HatGegner = True
            else:
                HatGegner = random.random() < GegnerChance                                  #Wahr oder Falsch(Boolschere Wert) mit Wahr wenn die zufällige Zahl zwischen 0 und 1 kleiner als die gegener Chance ist
            Raeume.append(Raum(HatGegner, None))                                            #Erzeugt ein Objekt der Klasse Raum das entweder einen Gegner hat oder nicht
        return Raeume

def GegnerErzeugen(Spieler):                                                                #Erzeugt einen Gegner der in etwa auf dem Level des Spielers ist und gibt ihm ein zufälliges Loot Item
    if Spieler.level == 1:                                                                  #Damit der Gegner nicht unter Level 1 ist
        GegnerLevel = 1                                                                     #Wenn der Spieler Level 1 ist, ist der Gegener auch Level 1 damit der Spieler nicht direkt verliert
    else:
        GegnerLevel = max(1, random.randint(Spieler.level - 2, Spieler.level + 5))          #2 Level weniger bis 5 Level mehr als der Spieler mind. 1
    LootName = random.choice(WaffenListe)                                                   #Zufällige Waffe aus der Waffen Liste
    LootPower = round(GegnerLevel * random.uniform(0.8, 1.2) + random.randint(0, 5),0)      #Zufällige Power der Waffe abhängig vom Gegner Level
    return Gegner(LebenFuerLevel(GegnerLevel), StaerkeFuerLevel(GegnerLevel),               #Gibt einen Gegner zurück mit Leben, Stärke, Level und Loot Item
                  GegnerLevel, Waffe(LootPower, LootName))

def KampfRunde(Spieler, AktuellerRaum):                                                     #Nimmt ein Spieler Objekt und das aktuellen Raum Objekt als Parameter und führt eine Kampfrunde durch
    Feind = AktuellerRaum.Gegner
    
    Schaden = Spieler.angreifen(Feind)                                                      #Greift den Gegener mit der angreifen Methode an
    print("Du machst " + str(Schaden) + " Schaden. Gegner hat noch " + str(max(0, Feind.leben)) + " Leben.")    #Gibt aus wie viel Schaden der Spieler gemacht hat und wie viel Leben der Gegner noch hat
    
    if Feind.leben <= 0:                                                                    #Wenn der Gegner besiegt wurde, wird der Loot des Gegners dem Spieler Inventar hinzugefügt und der Spieler bekommt ein Level Up
        print("Gegner besiegt! Loot: " + str(Feind.loot))
        Spieler.inventar.append(Feind.loot)
        Spieler.levelErhoehen()
        print("Du bist jetzt Level " + str(Spieler.level) )
        AktuellerRaum.HatGegner = False                                                     #Setzt HatGegner auf False und Gegner auf None, damit der Raum keinen Gegner mehr hat
        AktuellerRaum.Gegner = None
        return
    
    Schaden = Feind.angreifen(Spieler)                                                      #Der Gegner greift den Spieler an und der Schaden wird berechnet
    print("Der Gegner macht " + str(Schaden) + " Schaden. Du hast noch " + str(max(0, Spieler.leben)) + " Leben.")      #s.o.
    
    
def Main():
    Faeuste = Waffe(0, "Fäuste")                                                            #Fängt mir Fäusten an. Sie haben keine Power und somit keinen extra schaden
    Held = Spieler(LebenFuerLevel(1), StaerkeFuerLevel(1), 1, [Faeuste], Faeuste)
    Karte = KarteErzeugen()
    Position = 0
    Weglaufen = 2

    while Held.leben > 0:                                                                   #Während der Spieler noch Leben hat, wird das Spiel immer wiederhohlt
        AktuellerRaum = Karte[Position]

        if AktuellerRaum.HatGegner and AktuellerRaum.Gegner is None:                        #Gegner erst beim Betreten erzeugen, damit sein Level zum Spieler passt. Gegner wird nur erzeugt, wenn der Raum einen Gegner haben soll und noch kein Gegner existiert.
            AktuellerRaum.Gegner = GegnerErzeugen(Held)

        print("\nRaum " + str(Position + 1) + "/" + str(len(Karte)))
        if AktuellerRaum.HatGegner:                                                         #Gibt aus ob der Raum einen Gegner hat und wenn ja, dessen Level und Leben
            print("Gegner: Level " + str(AktuellerRaum.Gegner.level) + ", Leben " + str(AktuellerRaum.Gegner.leben))        
        else:
            print("Der Raum ist leer.")

        print("Du: Level " + str(Held.level) + " | Leben " + str(Held.leben) + " | Stärke " + str(Held.staerke) +" | Waffe: " + Held.hand.name + " ("+ str(Held.hand.power) + ")")       #Gibt das Level und wie viel Leben und Stärke er hat aus
        print("1 Angreifen | 2 Vorbeilaufen | 3 Inventar | 4 Waffe wechseln | 5 Weiter ")                                                      #Optionen die der Spieler hat
        Eingabe = input("> ")

        if Eingabe == "1":                                                                                                      #Führt eine Kampfrunde aus wenn der Raum einen Gegner hat 
            if AktuellerRaum.HatGegner:
                KampfRunde(Held, AktuellerRaum)
            else:
                print("Hier ist kein Gegner.")
        elif Eingabe == "2":                                                                #Lässt den Spieler Weglaufen, aber nur wenn er noch Weglaufen kann (max. 2 Mal).
            if Weglaufen > 0:                                                               #Erhöht die Position und somit in welchem Raum der SPiel ist. Er geht somit eien Raum weiter.
                Position += 1
                Weglaufen -= 1
                print("Du läufst weg. Du kannst noch " + str(Weglaufen) + " Mal weglaufen.")
            else:
                print("Du kannst nicht mehr weglaufen.")
            if Position >= len(Karte):                          
                print("Du hast den letzten Raum verlassen. Gewonnen!")
                return
        elif Eingabe == "3":
            Held.inventarAnzeigen()
        elif Eingabe == "4":                                                                #Lässt den Spieler seine Waffe wechseln, indem er den Slot des Inventars angibt.
            Held.inventarAnzeigen()
            Slot = input("Slot: ")
            if Slot.isdigit() and 1 <= int(Slot) <= len(Held.inventar):                     #Wenn die Eingabe eine Zahl zwischen 1 und der Länge des Inventars ist, wird die Waffe gewechselt.
                Held.handAendern(int(Slot))
            else:
                print("Ungültiger Slot.")
        elif Eingabe == "5": 
            if AktuellerRaum.HatGegner:
                print("Du kannst nicht weitergehen, während ein Gegner da ist.")
            elif Position >= len(Karte) - 1:
                print("Du hast den letzten Raum verlassen. Gewonnen!")
                return
            else:
                Position += 1
        else:
            print("Ungültige Eingabe.")

    print("Game Over.")


Main()