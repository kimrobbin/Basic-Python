import random
import os 



tilfeldig_tall = random.randint(1, 100)




def linje():
    print("-------------------------")
    
def game():
    user_guess = input("Gjett et tall mellom 1-100: ")
    
    global tilfeldig_tall
    os.system("cls")
    # His tallet er possitivt så er tallet større
    if int(tilfeldig_tall) -  int(user_guess) > 0: 
        tallet = print (f"Tallet er større en {user_guess} ")
        linje()
        user_guess = input("Gjett et nytt tall: ")
        
    elif int(tilfeldig_tall) -  int(user_guess) < 0: 
        tallet = print (f"Tallet er mindre en {user_guess} ")
        linje()
        user_guess = input("Gjett et nytt tall: ")


    if int(user_guess) != int(tilfeldig_tall):
        
        print(f"Du gjettet feil, tallet er ikke {tallet} ")
        
    elif int(user_guess) == int(tilfeldig_tall):
        
        print(f"Du gjettet riktig tallet som er {tilfeldig_tall} ")
        linje
        input("Trykk enter for å starte på nytt: ")
        tilfeldig_tall = random.randint(1, 100)

       
       
        
while True:
    game()