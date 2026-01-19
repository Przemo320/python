def fibonaci(n):
    pierwsza = 0
    druga = 1
    yield pierwsza
    yield druga
    for i in range(n-2):
        wynik = pierwsza + druga
        yield wynik
        pierwsza = druga
        druga = wynik
        
pytanie = int(input("Ile liczb ciągu fibonacciego chcesz wygenerować?"))
a = fibonaci(pytanie)

for i in a:
    print(i)