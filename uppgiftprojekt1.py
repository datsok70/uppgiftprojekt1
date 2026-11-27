from bcolors import bcolors
"""
Ett spel där användaren ska gissa ett hemligt tal mellan 1 och 100.
Användaren får sju försök per omgång.
"""

__author__ = "Ludvig"
__version__ = "0.0.1"
__email__ = "ludvig.hafgrenwikman@ga.dbgy.se"

import random

spela_igen = "ja"

while spela_igen == "ja":

    hemligt_tal = random.randint(1, 100)
    försök = 7
    gissat_rätt = False

    print(bcolors.BLUE + "Välkommen!" + bcolors.DEFAULT)
    print("Jag tänker på ett tal mellan 1 och 100.")
    print("Du har 7 försök på dig.")
    print("Skriv 'avsluta' om du vill sluta spela.")

    while försök > 0 and gissat_rätt == False:

        print("\nDu har", försök, "försök kvar.")
        gissning = input("Gissa ett tal: ")

        if gissning.lower() == "avsluta":
            print(bcolors.RED + "Du avslutade spelet." + bcolors.DEFAULT)
            spela_igen = "nej"
            break

        try:
            gissning = int(gissning)

            if gissning < 1 or gissning > 100:
                print(bcolors.YELLOW + "Du måste gissa ett tal mellan 1 och 100." + bcolors.DEFAULT)

            else:
                försök = försök - 1

                if gissning == hemligt_tal:
                    print(bcolors.GREEN + "Grattis! Du gissade rätt!" + bcolors.DEFAULT)
                    gissat_rätt = True

                elif gissning < hemligt_tal:
                    print(bcolors.YELLOW + "För lågt!" + bcolors.DEFAULT)

                else:
                    print(bcolors.YELLOW + "För högt! Gissa på ett lägre tal." + bcolors.DEFAULT)

        except ValueError:
            print(bcolors.RED + "Felaktig inmatning! Skriv ett heltal eller 'avsluta'." + bcolors.DEFAULT)

    if spela_igen == "nej":
        break

    if gissat_rätt == False:
        print(bcolors.RED + "Du har slut på försök!" + bcolors.DEFAULT)
        print("Det hemliga talet var:", hemligt_tal)

    spela_igen = input("\nVill du spela igen? (ja/nej): ").lower()

    while spela_igen != "ja" and spela_igen != "nej":
        spela_igen = input("Skriv ja eller nej: ").lower()
print(bcolors.DEFAULT)
