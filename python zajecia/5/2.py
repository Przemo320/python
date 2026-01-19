class Gracz:
    liczba_graczy = 0
    def __init__ (self,imie,hp):
        self.imie = imie
        self.hp = hp
        Gracz.liczba_graczy += 1
        
    def przedstaw_sie (self):
        return (f"Gracz {self.imie} HP: {self.hp}")
    
    def __repr__(self):
        return f"Gracz (imie={self.imie}, hp = {self.hp})"
    
    def otrzymaj_obazenia(self, ilosc):
        self.hp = self.hp - ilosc
        print(f"Zadano {ilosc} obrazen graczowi {self.imie}!")
        if self.hp <=0:
            print(f"Gracz {self.imie} zostal pokonany!")
        else:
            print(f"Graczowi {self.imie} pozostało {self.hp} HP!")
            
class Wojownik(Gracz):
    def __init__(self,imie,hp,sila):
        super().__init__(imie,hp)
        self.sila = sila

    def atak(self):
        self.hp -= self.sila
        print(f"Zaatakowano gracza {self.imie} siłą {self.sila}! Pozostało mu {self.hp} HP!")
        
    def przedstaw_sie(self):
        super().przedstaw_sie()
        return(f"Gracz {self.imie}. HP {self.hp}. Siła {self.sila}")
        
class Mag(Gracz):
    def __init__(self, imie, hp, mana):
        super().__init__(imie, hp)
        self.mana = mana
        
    def przedstaw_sie(self):
        super().przedstaw_sie()
        return(f"Mam {self.mana} many!")
        
gracz1 = Gracz("Gracz",100)
wojownik1 = Wojownik("Hagrid", 100, 30)
mag1 = Mag("Ktos", 50, 70)

druzyna = [gracz1,wojownik1,mag1]
for i in druzyna:
    print(i.przedstaw_sie())



        

