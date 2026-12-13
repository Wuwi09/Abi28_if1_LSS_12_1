import random

class Charakter:
    def __init__(self, Leben, Staerke, Level):
        self.Leben = Leben
        self.Staerke = Staerke
        self.Level = Level

    def SchadenBerechnen(self):                                                             #Berechnet den Schaden bei Charakter nur die Stärke bei Spieler + Waffen Power
        CriticalHit= random.random() < 0.1 
        if CriticalHit:
            print("Der Gegner hat einen kritischen Treffer gelandet!")
            return round(self.Staerke*(random.uniform(2, 2.5)))                             #random.uniform gibt eine zufällige Zahl zwischen 2.0 und 2.5 zurück, damit der Schaden nicht immer gleich ist. Wird auf die nächste ganze Zahl gerundet
        return round(self.Staerke*(random.uniform(0.9, 1.1)))                               #s.o. aber ein bisschen weniger Schaden als der Spieler im durchschnitt

        
    def Angreifen(self, Ziel):                                                              #Angreifen     
        Schaden = self.SchadenBerechnen()
        Ziel.Leben -= Schaden
        return Schaden

class Spieler(Charakter):
    def __init__(self, Leben, Staerke, Level, Inventar, Hand):
        super().__init__(Leben, Staerke, Level)
        self.Inventar = Inventar
        self.Hand = Hand

    def InventarAnzeigen(self):
        Index = 1
        for Item in self.Inventar:                                                          #Geht als Schleife durch alle Items in der List 
            Ausgabe = ""
            if Item is self.Hand:
                Ausgabe = " <- in der Hand"                                                 #Zeigt an welches Item in der Hand ist
            print("  " + str(Index) + ": " + str(Item) + Ausgabe)
            Index += 1

    def HandAendern(self, Slot):
        self.Hand = self.Inventar[Slot - 1]

    def LevelErhoehen(self):                                                                #Leben und Stärke sind abhängig vom Spieler Level und werden bei Levelaufstieg auf den korrekten Wert gesetzt
        self.Level += LevelProKill
        self.Leben = LebenFuerLevel(self.Level)                                             #volle Heilung
        self.Staerke = StaerkeFuerLevel(self.Level)

    def SchadenBerechnen(self):                                                             #Gleiche Methode wie oben nur + Waffen Power
        return round(self.Staerke*(random.uniform(0.95, 1.2)) + self.Hand.Power)            #s.o. aber ein bisschen mehr Schaden als der Gegner im durchschnitt


class Gegner(Charakter):
    def __init__(self, Leben, Staerke, Level, Loot):
        super().__init__(Leben, Staerke, Level)
        self.Loot = Loot


class Waffe:
    def __init__(self, Power, Name):
        self.Power = Power
        self.Name = Name

    def __str__(self):                                                                      #__str__ ist wie __init__ eine von Python definierte Funktion die kontrolliert was passiert wenn man ein Objekt printed. Hier: 'Name' (Power 'Power') z.B. Schwert (Power 10)
        return str(self.Name) + " (Power " + str(self.Power) + ")"

class Raum:
    def __init__(self,HatGegner,Gegner):
        self.HatGegner = HatGegner
        self.Gegner = Gegner

LevelProKill = 10
RaumAnzahl = 10
GegnerChance = 0.8

WaffenListe = ["Schwert", "Axt", "Dolch", "Speer"]

def LebenFuerLevel(Level):                                                                  #Leicht änderbar wie viele Leben der Spieler hat je nach dem was sein Level ist
    return 50 + Level * 10

def StaerkeFuerLevel(Level):                                                                #Gleich wie oben nur für Stärke
    return 5 + Level * 2

def KarteErzeugen():
    Raeume = []
    for i in range(RaumAnzahl):                                                             #Wiederholt RaumAnzahl-mal
        if i == RaumAnzahl - 1:                                                             #Damit der letzte Raum immer einen Gegner hat
            HatGegner = True
        else:
            HatGegner = random.random() < GegnerChance                                      #Wahr oder Falsch(Boolescher Wert) mit Wahr wenn die zufällige Zahl zwischen 0 und 1 kleiner als die Gegnerchance ist
        Raeume.append(Raum(HatGegner, None))                                                #Erzeugt ein Objekt der Klasse Raum das entweder einen Gegner hat oder nicht
    return Raeume

def GegnerErzeugen(Spieler):                                                                #Erzeugt einen Gegner der in etwa auf dem Level des Spielers ist und gibt ihm ein zufälliges Loot Item
    if Spieler.Level == 1:                                                                  #Damit der Gegner nicht unter Level 1 ist
        GegnerLevel = 1                                                                     #Wenn der Spieler Level 1 ist, ist der Gegner auch Level 1 damit der Spieler nicht direkt verliert
    else:
        GegnerLevel = max(1, random.randint(Spieler.Level - 2, Spieler.Level + 5))          #2 Level weniger bis 5 Level mehr als der Spieler mind. 1
    LootName = random.choice(WaffenListe)                                                   #Zufällige Waffe aus der Waffen Liste
    LootPower = round(GegnerLevel * random.uniform(0.8, 1.2) + random.randint(0, 5))        #Zufällige Power der Waffe abhängig vom Gegner Level
    return Gegner(LebenFuerLevel(GegnerLevel), StaerkeFuerLevel(GegnerLevel),               #Gibt einen Gegner zurück mit Leben, Stärke, Level und Loot Item
                  GegnerLevel, Waffe(LootPower, LootName))

def KampfRunde(Spieler, AktuellerRaum):                                                     #Nimmt ein Spieler Objekt und das aktuelle Raum Objekt als Parameter und führt eine Kampfrunde durch
    Feind = AktuellerRaum.Gegner
    
    Schaden = Spieler.Angreifen(Feind)                                                      #Greift den Gegner mit der Angreifen Methode an
    print("Du machst " + str(Schaden) + " Schaden. Gegner hat noch " + str(max(0, Feind.Leben)) + " Leben.")    #Gibt aus wie viel Schaden der Spieler gemacht hat und wie viel Leben der Gegner noch hat
    
    if Feind.Leben <= 0:                                                                    #Wenn der Gegner besiegt wurde, wird der Loot des Gegners dem Spieler Inventar hinzugefügt und der Spieler bekommt ein Level Up
        print("Gegner besiegt! Loot: " + str(Feind.Loot))
        Spieler.Inventar.append(Feind.Loot)
        Spieler.LevelErhoehen()
        print("Du bist jetzt Level " + str(Spieler.Level) )
        AktuellerRaum.HatGegner = False                                                     #Setzt HatGegner auf False und Gegner auf None, damit der Raum keinen Gegner mehr hat
        AktuellerRaum.Gegner = None
        return
    
    Schaden = Feind.Angreifen(Spieler)                                                      #Der Gegner greift den Spieler an und der Schaden wird berechnet
    print("Der Gegner macht " + str(Schaden) + " Schaden. Du hast noch " + str(max(0, Spieler.Leben)) + " Leben.")      #s.o.
    
    
def Main():
    Faeuste = Waffe(0, "Fäuste")                                                            #Fängt mit Fäusten an. Sie haben keine Power und somit keinen extra Schaden
    Held = Spieler(LebenFuerLevel(1), StaerkeFuerLevel(1), 1, [Faeuste], Faeuste)
    Karte = KarteErzeugen()
    Position = 0
    Vorbeilaufen = 2

    while Held.Leben > 0:                                                                   #Während der Spieler noch Leben hat, wird das Spiel immer wiederholt
        AktuellerRaum = Karte[Position]

        if AktuellerRaum.HatGegner and AktuellerRaum.Gegner is None:                        #Gegner erst beim Betreten erzeugen, damit sein Level zum Spieler passt. Gegner wird nur erzeugt, wenn der Raum einen Gegner haben soll und noch kein Gegner existiert.
            AktuellerRaum.Gegner = GegnerErzeugen(Held)

        print("\nRaum " + str(Position + 1) + "/" + str(len(Karte)))
        if AktuellerRaum.HatGegner:                                                         #Gibt aus ob der Raum einen Gegner hat und wenn ja, dessen Level und Leben
            print("Gegner: Level " + str(AktuellerRaum.Gegner.Level) + ", Leben " + str(AktuellerRaum.Gegner.Leben))        
        else:
            print("Der Raum ist leer.")

        print("Du: Level " + str(Held.Level) + " | Leben " + str(Held.Leben) + " | Stärke " + str(Held.Staerke) +" | Waffe: " + Held.Hand.Name + " ("+ str(Held.Hand.Power) + ")")       #Gibt das Level und wie viel Leben und Stärke er hat aus
        print("1 Angreifen | 2 Vorbeilaufen | 3 Inventar | 4 Waffe wechseln | 5 Weiter ")   #Optionen die der Spieler hat
        Eingabe = input("> ")

        if Eingabe == "1":                                                                  #Führt eine Kampfrunde aus wenn der Raum einen Gegner hat 
            if AktuellerRaum.HatGegner:
                KampfRunde(Held, AktuellerRaum)
            else:
                print("Hier ist kein Gegner.")
        elif Eingabe == "2":                                                                #Lässt den Spieler Vorbeilaufen, aber nur wenn er noch vorbeilaufen kann (max. 2 Mal).
            if Vorbeilaufen > 0 and Position != len(Karte)  -1:                             #Erhöht die Position und somit in welchem Raum der Spieler ist. Er geht somit einen Raum weiter. Außer im letzten Raum(Raum 10 mit Index 9). 
                Position += 1
                Vorbeilaufen -= 1
                print("Du läufst vorbei. Du kannst noch " + str(Vorbeilaufen) + " Mal vorbeilaufen.")
            else:
                print("Du kannst nicht mehr vorbeilaufen.")

        elif Eingabe == "3":
            Held.InventarAnzeigen()
        elif Eingabe == "4":                                                                #Lässt den Spieler seine Waffe wechseln, indem er den Slot des Inventars angibt.
            Held.InventarAnzeigen()
            Slot = input("Slot: ")
            if Slot.isdigit() and 1 <= int(Slot) <= len(Held.Inventar):                     #Wenn die Eingabe eine Zahl zwischen 1 und der Länge des Inventars ist, wird die Waffe gewechselt.
                Held.HandAendern(int(Slot))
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