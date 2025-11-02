#Hier staat de speler + het neerzetten van een schip waar je wil 

import bord #dit is het bord bestand dus bord.py

class Speler:
    def __init__(self, naam, bord_grootte, schepen_lijst):
        self.naam = naam
        self.bord = bord.maak_bord(bord_grootte)
        self.schepen = schepen_lijst 
        self.gemist = 0 # deze en die hier onder is voor de overwinning en score 
        self.geraakt = 0 
    def plaats_schepen(self):
        print(f"\n--- {self.naam}, je mag nu je schepen neerzetten ---")
        # we gaan nu eerst alle schepe nna
        for lengte in self.schepen: 
            geplaatst = False 
            while not geplaatst:
                #Waar liggen ze
                print("\nDit is je bord:")
                bord.toon_bord(self.bord, verberg_schepen=False)
                print(f"Je moet nu een schip met de lengte {lengte} neerzetten.")

                coord_tekst = input("Geef het beginvak (bijvoorbeeld A1): ")
                plek = bord.lees_coord(coord_tekst, len(self.bord))
                if plek is None:
                    print("--> Dit is niet een geldige locatie, probeer het nog eens")
                    continue
                r, c = plek
                richting = input("Horizontaal (h) of verticaal (v)? ").lower()
                if richting == "h":
                    horizontaal = True  
                elif richting == "v":
                    horizontaal = False 
                else:
                    print("--> Typ 'h' of 'v'.")
                    continue
                #koekeloeren of het past 
                if bord.past_schip(self.bord,r,c,lengte,horizontaal):
                    bord.zet_schip_neer(self.bord,r,c,lengte,horizontaal)
                    geplaatst = True
                    print("je hebt het schip geplaatst:)")
