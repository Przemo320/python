class Gracz:
    liczba_graczy = 0
    def __init__ (self,imie,hp):
        self.imie = imie
        self.hp = hp
        Gracz.liczba_graczy += 1
        
    def __str__ (self):
        return f"Gracz {self.imie} HP: {self.hp}"
    
    def __repr__(self):
        return f"Gracz (imie={self.imie}, hp = {self.hp})"
    
    def otrzymaj_obazenia(self, ilosc):
        self.hp = self.hp - ilosc
        print(f"Zadano {ilosc} obrazen graczowi {self.imie}!")
        if self.hp <=0:
            print(f"Gracz {self.imie} zostal pokonany!")
        else:
            print(f"Graczowi {self.imie} pozostało {self.hp} HP!")
    
        
print(f"Obecna liczba graczy to {Gracz.liczba_graczy}")
gracz1 = Gracz("Patryk",100)
gracz2 = Gracz("Legolas",80)



print(f"Obecna liczba graczy to {Gracz.liczba_graczy}")
print(gracz1.__str__())
print(gracz2.__str__())
gracz1.otrzymaj_obazenia(18)
print(gracz1.__str__())