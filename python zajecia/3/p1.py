x = "Jestem globalny"

def funkcja_zewnetrzna():
    x = "Enclosing"
    def funkcjalokalna():
        x = "Jestem lokalny"
        print(x)
        
funkcja_zewnetrzna()
print(x)
