def generator():
    print("Zaraz zwroce pierwsza wartosc")
    yield "pierwsza wartosc"
    print("Zaraz zwroce drugą wartosc")
    yield "druga wartosc"
    
    
gen = generator()
    
print(next(gen))
print(next(gen))