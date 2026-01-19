import math

def oblicz_pole(figura,a=0,b=0,r=0):
    if figura.lower() == "prostokat" or figura.lower() == "prostokąt":
        return a * b
    elif figura.lower() == "kolo" or figura.lower() == "koło":
        return round(math.pi * (r*r))
    else:
        return None
    
    
print(f"Pole mojego kwadratu o bokach 6 i 4 to {oblicz_pole("prostokat",6,4)}")
print(f"Pole mojego koła o promieniu 6 to {oblicz_pole("kolo",r=6)}")