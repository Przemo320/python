import time

def mierz_czas(funkcjadoudekorowania):
    def wrapper(*args,**kwargs):
        a = time.time()
        print(f"Start funkcji {funkcjadoudekorowania.__name__}!")
        wynik = funkcjadoudekorowania(*args,**kwargs)
        b = time.time()
        d = b-a
        c = round(d,3)
        print(f"Wykonala sie w czasie: {c}s!")
        return wynik
    return wrapper

@mierz_czas
def dlugie_obliczenia(a,b):
    print(f"Przetwarzam {a} i {b}!")
    time.sleep(1)
    return a+b
    
    
@mierz_czas
def przywitaj(imie):
    print(f"Witaj {imie}")
    

przywitaj("Ania")
print(f"Wynik to {dlugie_obliczenia(6,5)}")