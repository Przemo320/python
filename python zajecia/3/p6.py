def loguj(funkcjadoudekorowania):
    def wrapper():
        print(f"Start funkcji {funkcjadoudekorowania.__name__}!")
        funkcjadoudekorowania()
        print(f"Koniec funkcji {funkcjadoudekorowania.__name__}!")
        
    return wrapper

@loguj
def prosta_funkcja():
    print("Wykonuję prostą funkcję!!!")
    
    
prosta_funkcja()