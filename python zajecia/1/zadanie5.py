kontakty = {}

while True:
    print("*********")
    print("MENU OPCJI")
    print("Dodaj kontakt [D]")
    print("Wyświetl kontakt [W]")
    print("Usuń kontakt [U]")
    print("Wyświetl wszystko [A]")
    print("Zakończ [Z]")
    print("*********")
    opcja = input()

    if opcja.lower() == "d":
        nazwa = input("Podaj nazwe kontaktu:\n")
        numer = input("Podaj numer kontaktu:\n")
        kontakty[nazwa] = numer
    elif opcja.lower() == "w":
        nazwa = input("Jaki kontakt chcesz wyszukać?\n")
        if nazwa in kontakty:
            print("Numer",nazwa,"to",kontakty[nazwa])
        else:
            print("Kontakt nie istnieje!")
    elif opcja.lower() == "u":
        nazwa = input("Nazwa kontaktu do usuniecia:\n")
        del kontakty[nazwa]
    elif opcja.lower() == "a":
        print("******MOJE KONTAKTY*****")
        for i,nr in kontakty.items():
            print("Nazwa:",nr,"Kontakt:",i)
        print("************************")
    elif opcja.lower() == "z":
        break
    else:
        print("Nieznana opcja! Spróbuj jeszcze raz!")