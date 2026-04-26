# Turvalliset valinnat verkossa
# Esimerkkiratkaisu jatkotehtävästä:

def kysy_kysymys(kysymys, vaihtoehdot, oikea_vastaus):
    print()
    print(kysymys)
    for vaihtoehto in vaihtoehdot:
        print(vaihtoehto)

    vastaus = input("Valitse A, B tai C: ").strip().upper()

    while vastaus not in ["A", "B", "C"]:
        vastaus = input("Anna vain A, B tai C: ").strip().upper()

    if vastaus == oikea_vastaus:
        print("Oikein!")
        return 1
    else:
        print("Väärin.")
        return 0


def nayta_lopputulos(pisteet):
    print("\nPeli päättyi.")
    print(f"Sait {pisteet}/3 pistettä.")

    if pisteet == 3:
        print("Loistavaa! Sait kaikki oikein.")
    elif pisteet == 2:
        print("Hyvä! Osasit jo paljon.")
    else:
        print("Harjoittele vielä lisää.")


def suorita_peli():
    pisteet = 0

    print("Tervetuloa visailemaan aiheesta: Turvalliset valinnat verkossa")
    input("Paina Enter aloittaaksesi..")

    pisteet += kysy_kysymys(
        "1. Saat sähköpostin tuntemattomalta lähettäjältä, jossa pyydetään klikkaamaan linkkiä nopeasti. Mitä teet?",
        [
            "A: Klikkaan linkkiä heti",
            "B: Tarkistan lähettäjän ja poistan viestin",
            "C: Lähetän viestin kaverille"
        ],
        "B"
    )

    pisteet += kysy_kysymys(
        "2. Kaveri pyytää salasanaasi, jotta voisi kirjautua puolestasi peliin. Mitä teet?",
        [
            "A: Annan salasanan, jos kyseessä on hyvä kaveri",
            "B: En anna salasanaa kenellekään",
            "C: Annan salasanan vain hetkeksi"
        ],
        "B"
    )

    pisteet += kysy_kysymys(
        "3. Millainen on vahva salasana?",
        [
            "A: Oma nimi ja syntymävuosi",
            "B: Lyhyt ja helppo sana",
            "C: Pitkä salasana, jossa on erilaisia merkkejä"
        ],
        "C"
    )

    nayta_lopputulos(pisteet)


def paaohjelma():
    while True:
        suorita_peli()

        uudelleen = input("\nHaluatko aloittaa alusta? (k/e): ").strip().lower()
        while uudelleen not in ["k", "e"]:
            uudelleen = input("Kirjoita k = kyllä tai e = ei: ").strip().lower()

        if uudelleen == "e":
            print("Ohjelma päättyy.")
            break

paaohjelma()
