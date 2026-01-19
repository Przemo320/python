imiona = ["anna","piotr","zofia"]
poprawione = []
duze = list(map(lambda x: poprawione.append(x.capitalize()),imiona))


print(f"Oto imiona podane: {imiona}")
print(f"Oto imiona poprawione: {poprawione}")




oceny = [5,3,2,5,4,2,3,4]
dobre_oceny = list(filter(lambda ocena: ocena >= 4,oceny))


print(f"Oceny: {oceny}")
print(f"Oceny większe lub równe 4: {dobre_oceny}")