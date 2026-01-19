produkty = [{
    "nazwa": "Jajko",
    "cena": 982.0
},
{
    "nazwa": "Chleb",
    "cena": 743.5
},
{
    "nazwa": "Maslo",
    "cena": 142.3
},
{
    "nazwa": "Mleko",
    "cena": 900.1
}
]

posortowane_produkty = sorted(produkty, key=lambda x:x["cena"],reverse=True)

