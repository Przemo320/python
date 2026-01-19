def raport(imie,stanowisko = "Pracownik", miasto = "Nieznane"):
    return f"=========RAPORT  UŻYTKOWNIKA==========\n Nazywasz się {imie}\n Pracujesz na stanowisku {stanowisko}\n Mieszkasz w {miasto}\n ====================================="

    

print(raport("Patryk"))
print(raport("Patryk",miasto= "Krakow"))
print(raport(imie="Patryk",miasto= "Krakow",stanowisko="Informatyk"))