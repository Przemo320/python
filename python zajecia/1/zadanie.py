pytanie = input("Podaj jeden ciag znakow z tagami:\n")

lista = pytanie.split(",")
lista2 = []

for i in lista:
    x = i.strip()
    lista2.append(x)

print("Liczba wszystkich tagów:",len(lista2))
print("Liczba unikalnych tagów:",len(set(lista2)),"\n")
print("Unikalne tagi posortowane alfabetycznie:")
for i in set(sorted(lista2)):
    print("-"+i)