def typ(funkcjadoudekorowania):
    def wrapper(*args,**kwargs):
        print(f"Start funkcji {funkcjadoudekorowania.__name__}!")
        wynik = funkcjadoudekorowania(*args,**kwargs)
        for i in wynik:
            if not isinstance(*args,int):
                return None
            if not isinstance(**kwargs,int):
                return None
        return wynik
    return wrapper


@typ(int)
def oblicz(a,b):
    return a+b

oblicz(3,7)