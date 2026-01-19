zakupy = []
produkt = ""
while True:
    produkt = input("Podaj produkt lub zakończ (KONIEC)\n")
    if  produkt.lower() == "koniec":
        break
    else:
        zakupy.append(produkt) 
        print("Dodano twój produkt o nazwie", produkt)

zakupy.sort()
a = 0
for produkt,indeks in enumerate(zakupy,start=0):
    print(produkt,",",indeks.capitalize())
    a += 1

print("Twoja lista ma ", a , "elementów!")
