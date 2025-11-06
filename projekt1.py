
#projekt1.PY: Gissa ett tal som är slumpmessigt taget av datorn

#__author__  = "Zacarias Salazar Åkerström Teinf24"
#__version__ = "1.0.0"
#__email__   = "zacariasmagnusjunior.salazarakerstrom@elev.ga.dbgy.se"

""""
Psuedo-kod:
Datorn tänker på ett tal mellan 1-100
Du har 7 gissningar på dig att gissa rätt nummer
efter spelet är slut ska du välja mellan stänga ner spelet eller köra en till match-
-oavsett om du van eller förlorade

"""
import random
import os
os.system("cls")


print("Väkommen till GissaTalet-Spelet")





while True:
    tries = 7
    number = random.randint(1,100)

    while tries > 0:
        try:
            guess = int(input("Gissa ett tal mellan 1-100: "))
            
        except:
            print("du måste skriva siffror, inga bokstäver")
            continue
        if guess == number:
            print(f"Du van!!! med {tries} försök kvar")
            break
        else:
            tries -= 1
            if guess > number:
                print("\nFör högt")
                print(f"du har {tries} försök kvar")
            elif guess < number:
                print("\n För lågt")
                print(f"du har {tries} försök kvar")
    
    if tries == 0:
        print(f"Du förlorade. Det rätta numrätt var {number}")
    retry = input("""
    Vill du köra igen?

    ja = j / nej = n
    """)
    if retry == "j":
        os.system("cls")
        continue

    elif retry == "n":
        print("Spelet avslutat")
        break
    break

    