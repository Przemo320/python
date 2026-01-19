uzytkownicy = [{
    "imie":"Anna",
    "zawod": "Specjalista",
    "pensja":1230
},{
    "imie":"Piotr",
    "zawod": "Manager",
    "pensja":8034
},{
    "imie":"Wiedzmin",
    "zawod": "Specjalista",
    "pensja":6700
}]

wszystko = 0
for user in uzytkownicy:
    wszystko = wszystko + user["pensja"]

print("Średnia zarobków to",wszystko/3)

maks = 0
for user in uzytkownicy:
    if user["pensja"] > maks:
        maks = user["pensja"]

for user in uzytkownicy:
    if user["pensja"] == maks:
        print("Najwięcej zarabia",user["imie"],"na stanowisku",user["zawod"])

for user in uzytkownicy:
    if user["zawod"] == "Specjalista":
        print(f"Specjalista to na przykład {user['imie']}")
    

    