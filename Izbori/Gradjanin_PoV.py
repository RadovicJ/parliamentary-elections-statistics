import Biracka_Mesta
import Stranke
import matplotlib.pyplot as plt

def main():
    command = "0"
    while command != "x":
        command = menu()
        if command == "1":
            showNumbers()
        elif command == "2":
            showResults()
        elif command == "3":
            graphResults()
        elif command == "4":
            graphSeats()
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
    print("\nMeni (Gradjanin):\n")
    print("1 - Prikazi opste brojke glasaca i glasackih listica")
    print("2 - Prikazi rezultate")
    print("3 - Prikazi grafik rezultata")
    print("4 - Prikazi grafik poslanika")
    print("x - Zatvorite program")
    
    
def showNumbers():
    print("\nBroj biraca upisan u biracki spisak:", Biracka_Mesta.voters())
    print("Broj biraca koji je glasao:", Biracka_Mesta.turnout())
    print("Procenat birača koji je glasao:", Biracka_Mesta.turnoutPercent(), "%")
    print("Broj vazecih glasackih listica:", Stranke.valid())
    print("Broj nevazecih glasackih listica:", Stranke.invalid())


def showResults():
    Stranke.sortParties()
    print(Stranke.headerParty())
    print(Stranke.formatPartiesExceptInvalid())


def graphResults():
    partije = Stranke.partiesList()
    percent = []
    parties = []
    for par in partije:
         if par["NoP"] != "0":
             parties.append(par["partyName"])
    for p in parties:
        paired = {}
        paired["party"] = p
        for par in partije:
            if p == par["partyName"]:
                tPercent = float(par["percent"])   
        paired["tPercent"] = tPercent
        percent.append(paired)
    labels = []
    sizes = []
    for par in percent:
        labels.append(par["party"])
        sizes.append(par["tPercent"])
    fig1, ax1 = plt.subplots()
    ax1.pie(sizes, labels = labels, autopct = "%1.2f%%")
    plt.show()


def graphSeats():
    partije = Stranke.partiesList()
    seats = []
    parties = []
    for par in partije:
         if par["seats"] != "0":
             parties.append(par["partyName"])
    for p in parties:
        paired = {}
        paired["party"] = p
        for par in partije:
            if p == par["partyName"]:
                tSeats = int(par["seats"])   
        paired["tSeats"] = tSeats
        seats.append(paired)
    seats.sort(key = lambda x: x["tSeats"])
    x_data = []
    y_data = []
    for par in seats:
        x_data.append(par["party"])
        y_data.append(par["tSeats"])
    plt.bar(x_data, y_data)
    plt.xlabel("Stranka")
    plt.ylabel("Broj poslanika")
    plt.xticks(rotation = 90)
    plt.show()