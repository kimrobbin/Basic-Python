def linje():
    print("-------------------------")

def menu():
    linje()
    print("Kalkulator")
    linje()
    print("1. pluss")
    print("2. minus")
    print("3. gange")
    print("4. deling")
    print("5. avslutt")
    matte = input("Velg et tall: ")
    return matte

def pluss():
    tall1 = input("Skriv det første tallet: ")
    tall2 = input("Skriv det andre tallet: ")
    
    if tall1.isnumeric() and tall2.isnumeric():
        sum = int(tall1) + int(tall2)
        print(f"Summen er {sum}")
        linje()
        input("Trykk en knapp for å forskette")
    else:
        
        print("Du skrev ikke in tallet ")
        
        input("Trykk en knapp for å prøve igjen")

def minus():    
    tall1 = input("Skriv det første tallet: ")
    tall2 = input("Skriv det andre tallet: ")
    
    if tall1.isnumeric() and tall2.isnumeric():
        sum = int(tall1) - int(tall2)
        print(f"Summen er {sum}")
        linje()
        input("Trykk en knapp for å forskette")
    else:
        
        print("Du skrev ikke in tallet ")
        
        input("Trykk en knapp for å prøve igjen")

def gange():
    tall1 = input("Skriv det første tallet: ")
    tall2 = input("Skriv det andre tallet: ")
    
    if tall1.isnumeric() and tall2.isnumeric():
        sum = int(tall1) * int(tall2)
        print(f"Summen er {sum}")
        linje()
        input("Trykk en knapp for å forskette")
    else:
        
        print("Du skrev ikke in tallet ")
        
        input("Trykk en knapp for å prøve igjen")    

def deling():
    tall1 = input("Skriv det første tallet: ")
    tall2 = input("Skriv inn tallet som skal delse: ")
    
    if tall1.isnumeric() and tall2.isnumeric():
        
        if int(tall2) != 0:
            sum = int(tall1) / int(tall2)
            print(f"Summen er {sum}")
            linje()
            input("Trykk en knapp for å forskette")
        else:
            print("Du kan ikke dele på 0")
            input("Trykk en knapp for å forskette")
            
    else:
        
        print("Du skrev ikke in tallet ")
        
        input("Trykk en knapp for å prøve igjen")




while True:
    # add_numbers()
   
    matte = menu()
    
    if matte == "1":
        pluss()
    elif matte == "2":
        minus()

    elif matte == "3":
        gange()

    elif matte == "4":
        deling()

    else:
        exit()
    
    
    