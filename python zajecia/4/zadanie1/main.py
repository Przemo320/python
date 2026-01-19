from narzedzia_firmowe.pomiar import mierz_czas
from time import sleep
from narzedzia_firmowe.formatowanie import wielkie

@mierz_czas
def losowa():
    print("Wykonywanie obliczen...")
    sleep(2)
    print("Wynik to 5")
    

wielkie("ala ma kota")
losowa()
