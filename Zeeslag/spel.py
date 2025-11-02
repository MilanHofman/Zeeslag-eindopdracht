#hier gaan we het spel echt bepalen dus omste beurten schieten etc.

import bord
import speler

# extra: uitleg laten zien
def toon_help():
    print("""
--- UITLEG ZEESLAG ---
- Je speelt met 2 spelers.
- Eerst plaatsen jullie je eigen schepen op je bord. LET OP: geef Horizontaal of Verticaal aan door h/v
- Je geeft een vak op met een LETTER en een CIJFER, bijvoorbeeld A1 of C5.
- Daarna schiet je om de beurt op het bord van de ander.
- X = raak, o = mis.
- Als alle schepen van iemand weg zijn, is het spel klaar. en laat zien wie er de echte matroos is!
    """)

def doe_beurt(aanvaller, verdediger):
    print(f"\n--- Beurt van {aanvaller.naam} ---")

    #het eigen bord tonen
    print("dit is je eigen bord:")
    bord.toon_bord(aanvaller.bord, verberg_schepen=False)

    # bord van de tegenstander laten zien alleen niet zijn schepen
    print(f"\ndit is het bord van {verdediger.naam}:")
    bord.toon_bord(verdediger.bord, verberg_schepen=True)

    grootte = len(verdediger.bord)
    geldig_schot = False
    while not geldig_schot:
        schot = input("waar wil je gaan schieten, bijvoorbeeld A1:")
        plek = bord.lees_coord(schot, grootte)
        if plek is None:
            print("Dit is niet een geldig coordinaat, probeer opnieuw")
            continue
        r, c = plek
        vak = verdediger.bord[r][c]

        #is er al geschoten?
        if vak == bord.Raak or vak == bord.Mis:
            print("je hebt op deze plek al een keer geschoten, probeer een andere!:)")
            continue

        geldig_schot = True
        if vak == bord.Schip:
            print("Hebbes! die is raak!")
            verdediger.bord[r][c] = bord.Raak
            aanvaller.geraakt += 1
        else:
            print("Jammer dat is een mis!")
            verdediger.bord[r][c] = bord.Mis
            aanvaller.gemist += 1


def start_spel():
    print("--- ZEESLAG ---")

    # extra: vragen of speler uitleg wil
    wil_uitleg = input("Wil je eerst de uitleg zien? (ja/nee): ").lower()
    if wil_uitleg == "ja":
        toon_help()

    #dit kun je veranderen voor eigen regels
    # extra: bordgrootte laten kiezen
    invoer_grootte = input("Hoe groot moet het bord zijn? (druk Enter voor 8): ")
    if invoer_grootte.strip() == "":
        bord_grootte = 8
    else:
        try:
            bord_grootte = int(invoer_grootte)
        except ValueError:
            print("Kon dit niet lezen, ik maak er 8 van.")
            bord_grootte = 8

    # extra: schepen laten kiezen
    invoer_schepen = input("Geef de lengtes van de schepen, bv. 4,3,2 (Enter = 4,3,2): ")
    if invoer_schepen.strip() == "":
        schepen = [4, 3, 2] #dit zijn de 3 schepen van elke speler
    else:
        delen = invoer_schepen.split(",")
        schepen = []
        for d in delen:
            d = d.strip()
            if d.isdigit():
                schepen.append(int(d))
        if len(schepen) == 0:
            print("Kon geen schepen lezen, ik gebruik 4,3,2.")
            schepen = [4, 3, 2]

    naam1 = input("naam van speler 1:")
    naam2 = input("naam van speler 2:")
    speler1 = speler.Speler(naam1, bord_grootte, schepen)
    speler2 = speler.Speler(naam2, bord_grootte, schepen)
    #eerste stap is beide spelers hun schepen laten neerzetten
    speler1.plaats_schepen()
    speler2.plaats_schepen()
    #nu het schieten
    aan_de_beurt = speler1
    wacht = speler2
    
    spel_klaar = False
    while not spel_klaar:
        doe_beurt(aan_de_beurt, wacht)
        #checken of de win conditie gehaald is, oftewel er geen schepen meer zijn
        if bord.alle_schepen_weg(wacht.bord):
            print(f"{aan_de_beurt.naam} je hebt gewonnen nu ben je een echte matroos! Ahoy!")
            print("\nScores:")
            print(f"{aan_de_beurt.naam} - gerakte schoten: {aan_de_beurt.geraakt}, gemiste schoten: {aan_de_beurt.gemist}")
            print(f"{wacht.naam} - gerakte schoten: {wacht.geraakt}, gemiste schoten: {wacht.gemist}")
            spel_klaar = True
        else:
            # kleine pauze zodat de andere speler kan wisselen zoder bord te toenen
            input("nu is de volgende speler aan zet! druk op enter")
            #het wisselen van de beurten
            temp = aan_de_beurt
            aan_de_beurt = wacht
            wacht = temp

        
#Het runnen van het bestand
if __name__ == "__main__":
    start_spel()
