def wyslij_email(adres,temat,tresc,*,priorytet="normalny"):
    print(f"Wysyłam mail do {adres}.\nTemat maila: {temat}.\nMail o tresci: {tresc}")
    print(f"Priorytet {priorytet}")
        
        
wyslij_email("ktos@gmail.com","Koty","Czesc lubisz koty?",priorytet="wysoki")