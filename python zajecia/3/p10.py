liczby = [1,2,3]


parzyste = list(filter(lambda x: x % 2 == 0, liczby))
kwadraty = list(map(lambda x: x ** 2, liczby))
print(kwadraty)
print(parzyste)