import Korisnici
import Biracka_Mesta
import Stranke


def main():
    command = "0"
    while command != "x":
        command = menu()
        if command == "1":
            inputPSC()
        elif command == "2":
            inputPSs()
        elif command == "3":
            inputParties()
        elif command == "4":
            checkData()
    print("\nProgram je zatvoren.")
    
    
def menu():
    printMenu()
    command = input("Izaberite opciju: ")
    while command.lower() not in ("1", "2", "3", "4", "x"):
        print("\nUnesite validnu komandu.")
        printMenu()
        command = input("Izaberite opciju: ")
    return command.lower()


def printMenu():
    print("\nMeni (RIK):\n")
    print("1 - Unos komisije na birackim mestima")
    print("2 - Unos birackih mesta i broja ljudi sa pravom glasa po birackim mestima")
    print("3 - Unos stranaka")
    print("4 - Pregled unetih podataka")
    print("x - Zatvorite program")
    
    
def inputPSC():
    kor = {}
    kor["username"] = input("Unesite korisnicko ime clana komisije: ")
    kor["password"] = input("Unesite lozinku clana komisije: ")
    kor["role"] = "k"
    availability = Korisnici.ifAvailable(kor["username"])
    if availability == True:
        Korisnici.addUsers(kor)
        Korisnici.saveUsers()
    else:
        print("\nKorisnicko ime je vec uneto.")


def inputPSs():
    bm = {}
    bm["PSname"] = input("Unesite naziv birackog mesta: ")
    bm["r2v"] = input("Unesite broj glasaca na birackom mestu: ")
    bm["turnout"] = "0"
    Biracka_Mesta.addPSs(bm)
    Biracka_Mesta.savePSs()


def inputParties():
    par = {}
    par["NoP"] = input("Unesite redni broj stranke na listi: ")
    par["partyName"] = input("Unesite naziv stranke: ")
    par["votes"] = "0"
    par["percent"] = "0"
    par["seats"] = "0"
    Stranke.addParties(par)
    Stranke.saveParties()
    
    
def checkData():
    print(Biracka_Mesta.headerPS())
    print(Biracka_Mesta.formatPSs())
    print(Stranke.headerParty())
    print(Stranke.formatParties())