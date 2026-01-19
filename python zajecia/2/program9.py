def imienazwisko(nazwa):
    nazwa1 = nazwa.split(" ")
    imie = nazwa1[0]
    nazwisko = nazwa1[1]
    return imie, nazwisko
    
print(f"Imię to {imienazwisko('Patryk Lipinski')[0]}")
print(f"Nazwisko to {imienazwisko('Patryk Lipinski')[1]}")
