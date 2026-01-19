def dodaj(a,b):
    return a+b

def odejmij(a,b):
    return a-b


def wykonaj_operacje(c,d,funkcja):
    print(f"Wykonuję funkcję: {funkcja.__name__} na argumentach {c} i {d}")
    return funkcja(c,d)
    
    
print(wykonaj_operacje(6,4,dodaj))
print(wykonaj_operacje(6,4,odejmij))