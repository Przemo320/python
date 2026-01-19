from functools import reduce

liczby = [2,6,3,8,0,9]


print("Największa:",reduce(lambda x,y:x if x > y else y,liczby))