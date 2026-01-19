def stworz_uzytkownika(imie,*,jest_adminem,aktywny):
    print(f"Tworzę użytkownika {imie}")
    if jest_adminem:
        print("Nadaje uprawnienia admina")
    if aktywny:
        print("Konto jest aktywne")
        
        
stworz_uzytkownika("Anna",jest_adminem=True,aktywny=True)
stworz_uzytkownika("Ja",jest_adminem=False,aktywny=True)
stworz_uzytkownika("Ktos",True,False)
    