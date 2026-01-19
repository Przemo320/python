def generuj_raport(**dane):
    print(f"Otrzymano słownik {dane}")
    print("Generuję raport!")
    print("===================")
    for klucz, wartosc in dane.items():
        print(f"{klucz.capitalize()}: {wartosc}")
    print("===================")
        
        
generuj_raport(imie =  "Jan",wiek = 40, miasto = "Gdynia")
