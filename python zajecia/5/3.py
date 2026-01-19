class Gracz:
    liczba_graczy = 0
    def __init__ (self,imie,hp):
        self.imie = imie
        self._hp = hp
        self.ekwipunek = Ekwipunek()
        Gracz.liczba_graczy += 1
        
    def przedstaw_sie (self):
        return (f"Gracz {self.imie} HP: {self._hp}")
    
    def __repr__(self):
        return f"Gracz (imie={self.imie}, hp = {self._hp})"
    
    def otrzymaj_obazenia(self, ilosc):
        self._hp = self.hp - ilosc
        print(f"Zadano {ilosc} obrazen graczowi {self.imie}!")
        if self.hp <=0:
            print(f"Gracz {self.imie} zostal pokonany!")
        else:
            print(f"Graczowi {self.imie} pozostało {self._hp} HP!")
    @property
    def hp(self):
        return self._hp
    
    @hp.setter
    def hp(self,nowa):
        self._hp = nowa
        if nowa<0:
            self._hp=0
    def __eq__(self,other):
         print(isinstance(other, Gracz))
        
    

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
    
    @classmethod
    def stworz_berserkera(cls,imie):
        return cls(imie=imie,hp=80,sila=40)
        
    def __add__(self,other):
            x = f"{self.imie}{other.imie}"

            x = Gracz(x,self.hp+other.hp)

            print("Stworzono super gracza!")
            print(x.przedstaw_sie())
        
    
class Ekwipunek(Gracz):
    def __init__(self):
        self.przedmioty = []
    def dodajp(self,przedmiot):
        self.przedmioty.append(przedmiot)
    def zobacz(self):
        print(self.przedmioty)
        
olaf = Wojownik.stworz_berserkera("Olaf")
patryk = Wojownik.stworz_berserkera("Patryk")
print(olaf.przedstaw_sie()) 
print(patryk.przedstaw_sie())
patryk == olaf
patryk + olaf