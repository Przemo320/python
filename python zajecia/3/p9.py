def licz_do_trzech():
    yield 1
    yield 2
    yield 3
    
licz = licz_do_trzech()
for i in licz:
    print(i)