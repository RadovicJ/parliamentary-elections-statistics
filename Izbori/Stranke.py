def loadParties():
    for line in open("stranke.txt", "r").readlines():
        if len(line) > 1:
            par = str2par(line)
            partije.append(par)
            
            
def str2par(line):
    if line[-1] == "\n":
        line = line[:-1]
    NoP, partyName, votes, percent, seats = line.split("|")
    par = {
        "NoP": NoP,
        "partyName": partyName,
        "votes": votes,
        "percent": percent,
        "seats": seats
    }
    return par


def par2str(par):
    return "|".join([par["NoP"], par["partyName"], par["votes"], par["percent"], par["seats"]])
                     

def saveParties():
    file = open("stranke.txt", "w")
    for par in partije:
        file.write(par2str(par))
        file.write("\n")
    file.close()
    
    
def addParties(par):
    partije.append(par)
    
    
def findParty(NoP):
    for par in partije:
        if par["NoP"] == NoP:
            return par
    return None


def headerParty():
    return \
        "\nBroj|Stranka    |Broj glasova|Procenat glasova|Broj Poslanika\n" \
        "----+-----------+------------+----------------+--------------"


def formatParties():
    result = ""
    for par in partije:
        result += "{0:4}|{1:11}|{2:12}|{3:16}|{4:14}".format(
            par["NoP"],
            par["partyName"],
            par["votes"],
            par["percent"],
            par["seats"]) + "\n"
    return result
    
    
def formatPartiesExceptInvalid():
    result = ""
    for par in partije:
        if par["NoP"] != "0":
            result += "{0:4}|{1:11}|{2:12}|{3:16}|{4:14}".format(
                par["NoP"],
                par["partyName"],
                par["votes"],
                par["percent"],
                par["seats"]) + "\n"
    return result


def invalid():
    for par in partije:
        if par["NoP"] == "0":
            return int(par["votes"])


def valid():
    valid = 0
    for par in partije:
        if par["NoP"] != "0":
            valid += int(par["votes"])
    return valid


def inputPercent():
    votes = valid()
    for par in partije:
        if par["NoP"] != "0":
            par["percent"] = round(int(par["votes"]) / votes * 100, 2)
            par["percent"] = str(par["percent"])
        

def tVotes():
    tVotes = 0
    for par in partije:
        if float(par["percent"]) > 5:
            tVotes += int(par["votes"])
    return tVotes


def inputSeats():
    thresholdVotes = tVotes()
    thresholdPercent = 0
    for par in partije:
        if float(par["percent"]) >= 5:
            thresholdPercent = round(int(par["votes"]) / thresholdVotes * 100, 2)
            par["seats"] = round(250 * thresholdPercent / 100, 0)
            par["seats"] = int(par["seats"])
            par["seats"] = str(par["seats"])


def sortParties():
    for par in partije:
        par["votes"] = int(par["votes"])
    partije.sort(key = lambda x: x["votes"], reverse = True)
    for par in partije:
        par["votes"] = str(par["votes"])
    
    
def partiesList():
    return partije


partije = []
loadParties()