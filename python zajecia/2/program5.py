def raport(imie,stanowisko = "Pracownik", miasto = "Nieznane"):
    print("=========RAPORT  UŻYTKOWNIKA==========")
    print(f"Nazywasz się {imie}")
    print(f"Pracujesz na stanowisku {stanowisko}")
    print(f"Mieszkasz w {miasto}")
    print("=======================================")
    

raport("Patryk")
raport("Patryk",miasto= "Krakow")
raport(imie="Patryk",miasto= "Krakow",stanowisko="Informatyk")