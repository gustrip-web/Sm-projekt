"""
Projekt 1: Personlig citatbank
Ett menybaserat program för att hantera citat med filhantering.
"""

import random

import json

citat =[]


print("\n")
def ladda_citat_fran_fil(filnamn):

    try:
        with open(filnamn, 'r') as js:
            d = json.load(js)
            js.close()
        l = len(d)
        for i in range(l):
            print(f"{d[i]["person"]} : { f"{d[i]["citat"]}"} " )
            print("\n")
            citat.append({"person":d[i]["person"],
                          "citat":d[i]["citat"]
                          })
    except:
        print("fa")
    
    """
    Laddar citat från en textfil.
    
    Parametrar:
        filnamn (str): Namnet på filen att läsa från
    
    Returnerar:
        list: En lista med alla citat (varje rad är ett citat)
              Returnerar tom lista om filen inte finns.
    """
    # TODO: Implementera funktionen
    # Tips: Använd try/except för att hantera FileNotFoundError
    # Tips: Använd open() med "r" och readlines()
    return citat


def spara_citat_till_fil(citatlista, filnamn):
    namn = input("Vad är namnet")
    citat = input("Vad är citatet")
    nr = (len(citatlista))
    citatlista.append({f"person {nr+1}":namn, f"citat {nr+1}":citat})
    with open(filnamn, 'w') as js:
        print(citatlista)
        dat = json.dump(citatlista, js)
        js.close()

    """
    Sparar alla citat till en textfil.
    
    Parametrar:
        citatlista (list): Listan med citat som ska sparas
        filnamn (str): Namnet på filen att skriva till
    """
    # TODO: Implementera funktionen
    # Tips: Använd open() med "w"
    # Tips: Loop'a igenom listan och skriv varje citat + "\n"
    pass


def visa_alla_citat(citatlista):
    lea = len(citatlista)
    print(lea)
    for i in range (lea):
        lagd = list(citatlista[i])
        och= len(lagd)
        print(lagd)
        """for b in range(och):
            if b == 1:
                print(lagd[b+2])"""
        
    """
    Skriver ut alla citat med numrering.
    
    Parametrar:
        citatlista (list): Listan med citat som ska visas
    """
    # TODO: Implementera funktionen
    # Tips: Använd enumerate() för att få index
    # Tips: Använd strip() för att ta bort radbrytningar


    pass


def lagg_till_citat(citatlista):
    """
    Lägger till ett nytt citat i listan.
    Användaren får mata in citat och författare.
    
    Parametrar:
        citatlista (list): Listan som citatet ska läggas till i
    
    Returnerar:
        bool: True om citatet lades till, False annars
    """
    # TODO: Implementera funktionen
    # Tips: Använd input() för att fråga efter citat och författare
    # Tips: Formatet bör vara "Citatet - Författare"
    pass


def slumpa_citat(citatlista):
    """
    Visar ett slumpmässigt citat från listan.
    
    Parametrar:
        citatlista (list): Listan att välja citat från
    """
    # TODO: Implementera funktionen
    # Tips: Använd random.randint() eller random.choice()
    # Tips: Kontrollera att listan inte är tom först
    pass

def ta_bort_citat(citatlista):
    pass

def huvudprogram():
    """
    Huvudprogrammet som styr menyn och programflödet.
    """
    while True:
        break
        print(""" 1. Ladda citaten      2. Spara citat
                  3. Visa alla citat
        val = input(int(Vad vill du göra?))
    pass""")
    


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()

ladda_citat_fran_fil("clas.json")
print(citat)
spara_citat_till_fil(citat, "clas.json")