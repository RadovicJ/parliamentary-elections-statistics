def loadPSs():
    for line in open("birackaMesta.txt", "r").readlines():
        if len(line) > 1:
            bm = str2bm(line)
            biralista.append(bm)
            
            
def str2bm(line):
    if line[-1] == "\n":
        line = line[:-1]
    PSname, r2v, turnout = line.split("|")
    bm = {
        "PSname": PSname,
        "r2v": r2v,
        "turnout": turnout
    }
    return bm


def bm2str(bm):
    return "|".join([bm["PSname"], bm["r2v"], bm["turnout"]])
                     

def savePSs():
    file = open("birackaMesta.txt", "w")
    for bm in biralista:
        file.write(bm2str(bm))
        file.write("\n")
    file.close()
    
    
def addPSs(bm):
    biralista.append(bm)


def findPS(PSname):
    for bm in biralista:
        if bm["PSname"].upper() == PSname.upper():
            return bm
    return None


def headerPS():
    return \
        "\nBiracko mesto    |Broj glasaca|Izlaznost\n" \
        "-----------------+------------+---------"
        

def formatPSs():
    result = ""
    for bm in biralista:
        result += "{0:17}|{1:12}|{2:9}".format(
            bm["PSname"],
            bm["r2v"],
            bm["turnout"]) + "\n"
    return result


def voters():
    voters = 0
    for bm in biralista:
        voters += int(bm["r2v"])
    return voters


def turnout():
    turnout = 0
    for bm in biralista:
        turnout += int(bm["turnout"])
    return turnout
        

def turnoutPercent():
    percent = round(turnout() / voters() * 100, 2)
    return percent
        

biralista = []
loadPSs()