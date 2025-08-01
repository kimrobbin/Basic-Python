# Starter mal for handleliste-program
import os

handleliste = []


def linje():
    print("--------------------------")


def vis_meny():
    os.system("cls")
    linje()
    print("Handleliste:")
    print("1. Legg til vare")
    print("2. Vis alle varer")
    print("3. Slett en vare")
    print("4. Tøm listen")
    print("5. Lagre til fil")
    print("6. Last inn fra fil")
    print("7. Avslutt")
    linje()


def legg_til_vare():
    user_input = input("Navn på vare: ")
    handleliste.append(user_input)
    


def vis_varer():
   
    for i, ting in enumerate(handleliste):
        print(f"Produkt: {ting}")
        
    input("Trykk enter... ")
    


def slett_vare():
    fjerne = input("Skriv hva du vil fjerne: ")
    try:
        handleliste.remove(fjerne)
        print("Fjernet")
        input("Trykk enter... ")
    except ValueError:    
        print("Finnes ikke")
        input("Trykk enter... ")
  


def tøm_liste():
    handleliste.clear()
    print("listen er tømt")
    input("Trykk enter... ")
    
def skriv_fil():
    with open("handleliste.txt", "w") as file:
        
        for i, ting in enumerate(handleliste):
            file.write(f"{ting} \n") 
    print("Handlelisten er lagret.")
    input("Trykk enter... ")        

def vis_fil():
    try:
        with open("handleliste.txt", "r") as file:
            global handleliste
            varer = file.readlines()
            
            handleliste = [varer.strip() for varer in varer]
            input("Enter.....")
            
        print("Handleliste lastet inn.")
    except FileNotFoundError:
        print("Fant ikke filen")
        input("Enter.....")
        
while True:
    vis_meny()
    valg = input("Velg et alternativ: ")

    if valg == "1":
        legg_til_vare()
        
    elif valg == "2":
        vis_varer()
        
    elif valg == "3":
        slett_vare()
        
    elif valg == "4":
        tøm_liste()
        
    elif valg == "5":
        skriv_fil() 
            
    elif valg == "6":    
        vis_fil()
    elif valg == "7":
        print("Avslutter programmet. Ha en fin dag!")
        break
    
    else:
        print("Ugyldig valg, prøv igjen.")
