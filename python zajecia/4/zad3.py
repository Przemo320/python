oceny = [2,5,3,4,2]


czy_mniejsza_od_3 = any(x < 3 for x in oceny)
czy_wszystkie_pozytywne = all( x >= 3 for x in oceny)
print(f"Czy jest ocena mniejsza od 3? -> {czy_mniejsza_od_3}")
print(f"Czy wszystkie oceny są pozytywne? od 3? -> {czy_wszystkie_pozytywne}")
