import Korisnici
import RIK_PoV
import KBM_PoV
import Gradjanin_PoV


def main():
    print("PARLAMENTARNI IZBORI")
    redirect = login()
    if redirect == "r":
        RIK_PoV.main()
    elif redirect == "k":
        KBM_PoV.main()
    elif redirect == "g":
        Gradjanin_PoV.main()
    else:
        print("\nNeispravni podaci za prijavu. Pokusajte ponovo.")


def login():
    username = input("Korisnicko ime: ")
    password = input("Lozinka: ")
    return Korisnici.login(username, password)


def printMain():
    print(main())


if __name__ == "__main__":
    main()