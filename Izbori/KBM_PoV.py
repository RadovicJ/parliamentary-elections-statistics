import Biracka_Mesta
import Stranke


def main():
    command = "0"
    while command != "x":
        command = menu()
        if command == "1":
            inputTurnout()
        elif command == "2":
            inputResults()
        elif command == "3":
            checkResults()
    print("\nProgram je zatvoren.")
    
    
def menu():
    printMenu()
    command = input("Izaberite opciju: ")
    while command.lower() not in ("1", "2", "3", "x"):
        print("\nUnesite validnu komandu.")
        printMenu()
        command = input("Izaberite opciju: ")
    return command.lower()


def printMenu():
    print("\nMeni (Komisija birackih mesta):\n")
    print("1 - Unos izlaznosti")
    print("2 - Unos rezultata")
    print("3 - Proverite unete rezultate")
    print("x - Zatvorite program")
    
    
def inputTurnout():
    PSname = input("Unesite naziv birackog mesta: ")
    bm = Biracka_Mesta.findPS(PSname)
    if bm == None:
        print("Ne postoji biracko mesto " + PSname + ".")
    else:
        bm["turnout"] = input("Unesite izlaznost na birackom mestu " + PSname + ": ")
        if int(bm["turnout"]) > int(bm["r2v"]):
            print("\nIzlaznost ne moze biti veca od broja glasaca u birackom spisku.")
            bm["turnout"] = input("Unesite izlaznost na birackom mestu " + PSname + ": ")
        Biracka_Mesta.savePSs()


def inputResults():
    PSname = input("Unesite naziv birackog mesta: ")
    bm = Biracka_Mesta.findPS(PSname)
    if bm == None:
        print("\nNe postoji biracko mesto " + PSname + ".")
    else:
        NoP = 0
        sumVotes = 0
        while NoP == NoP:
            NoP = str(NoP)
            par = Stranke.findParty(NoP)
            if par == None:
                break
            votes = int(input("Unesite broj glasova za " + par["partyName"] + ": "))
            sumVotes += votes
            par["votes"] = str(int(par["votes"]) + votes)
            NoP = int(NoP)
            NoP += 1
        if sumVotes == int(bm["turnout"]) or sumVotes == 0 or sumVotes == -int(bm["turnout"]):
            Stranke.saveParties()
        else:
            print("\nNije dobar unos glasova. Pokusajte ponovo.")
        
        
def checkResults():
    Stranke.inputPercent()
    Stranke.inputSeats()
    print("\n" + Stranke.headerParty())
    print(Stranke.formatParties())
    votes = Stranke.invalid() + Stranke.valid()
    turnout = Biracka_Mesta.turnout()
    if votes > turnout:
        print("Uneli ste više glasova.")
    elif votes < turnout:
        print("Uneli ste manje glasova.")
    else:
        print("Unos glasova je dobar.")
        Stranke.saveParties()