def login(username, password):
    for kor in korisnici:
        if kor["username"] == username and kor["password"] == password:
            return kor["role"]
    return False


def loadUsers():
    for line in open("korisnici.txt", "r").readlines():
        if len(line) > 1:
            kor = str2kor(line)
            korisnici.append(kor)
            
            
def str2kor(line):
    if line[-1] == "\n":
        line = line[:-1]
    username, password, role = line.split("|")
    kor = {
        "username": username,
        "password": password,
        "role": role
    }
    return kor


def kor2str(kor):
    return "|".join([kor["username"], kor["password"], kor["role"]])
                     

def saveUsers():
    file = open("korisnici.txt", "w")
    for kor in korisnici:
        file.write(kor2str(kor))
        file.write("\n")
    file.close()
    
def addUsers(kor):
    korisnici.append(kor)
    
    
def ifAvailable(username):
    for kor in korisnici:
        if kor["username"] == username:
            return False
    return True


korisnici = []
loadUsers()