from time import time
from narzedzia_firmowe.formatowanie import wielkie_wszystkie

def mierz_czas(f):  
    def wrap():
        a = time()
        print("=========WRAPPING=========")
        f()  
        b = time()
        czas = round(b - a,3)
        print("===========================")
        wielkie_wszystkie(f"czas wykonywania funkcji to {czas} sekund!")
        print("===========================")
    return wrap 
    
