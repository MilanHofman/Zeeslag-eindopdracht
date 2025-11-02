# Functies van alles wat met het bord te maken heeft

# Symbolen 
Water = "~"
Schip = "S"
Mis = "o"     
Raak = "X"

# bord maken
def maak_bord(grootte):
    bord = []
    for i in range(grootte):
        rij = []
        for j in range(grootte):
            rij.append(Water)
        bord.append(rij)
    return bord

# bord laten zien
def toon_bord(bord, verberg_schepen=False):
    grootte = len(bord)
    print("  ", end="")  # beetke meer ruimte aan de bovenkant

    # kolomnummers
    for k in range(1, grootte + 1):
        print(k, end=" ")
    print()

    # rijen
    for r in range(grootte):
        letter = chr(ord("A") + r)
        print(letter, end=" ")
        for c in range(grootte):
            teken = bord[r][c]
            # Schepen verbergen voor tegenstander
            if verberg_schepen and teken == Schip:
                print(Water, end=" ")
            else:
                print(teken, end=" ")
        print() 

# Tekst naar coordinaat omzetten
def lees_coord(tekst, grootte):
    tekst = tekst.strip().upper()
    if len(tekst) < 2:
        return None  #geen goede coordinaat

    rij_letter = tekst[0]

    # controle of het uberhaupt op het bord aanwzig is
    if rij_letter < "A" or rij_letter > chr(ord("A") + grootte - 1):
        return None

    
    kolom_stuk = tekst[1:] #rest ervan moet een nummer zijn
    if not kolom_stuk.isdigit():
        return None

    kolom = int(kolom_stuk)
    if kolom < 1 or kolom > grootte:
        return None

    r = ord(rij_letter) - ord("A")
    c = kolom - 1
    return (r, c)

# kijken of het schip past
def past_schip(bord, r, c, lengte, horizontaal):
    grootte = len(bord)
    if horizontaal:
        if c + lengte > grootte:
            return False
        for i in range(lengte):
            if bord[r][c + i] != Water:
                return False
    else:
        if r + lengte > grootte:
            return False
        for i in range(lengte):
            if bord[r + i][c] != Water:
                return False
    return True

# schip echt plaatsen
def zet_schip_neer(bord, r, c, lengte, horizontaal):
    if horizontaal:
        for i in range(lengte):
            bord[r][c + i] = Schip
    else:
        for i in range(lengte):
            bord[r + i][c] = Schip

# kijken naar een mogelijk win
def alle_schepen_weg(bord):
    for rij in bord:
        for vak in rij:
            if vak == Schip:
                return False
    return True  #als dit zo is dan is er een winnaar:)
