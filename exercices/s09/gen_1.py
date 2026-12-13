def generator(n):
    for i in range(n):
        yield i


## 03 MANI7RES:
"""
print(generator(5))   FAUXXXXXX
"""


"""
for num in generator(5):
    print(num)                    # 1 2 3 4   VRAIIIII
"""
"""
print(list(generator(5)))      [0, 1, 2, 3, 4] VRAIIII

"""

"""
gen = generator(5)
print(next(gen))        # Affiche : 0
print(next(gen))        # Affiche : 1
print(next(gen))        # Affiche : 2          VRAIIII
print(next(gen))        # Affiche : 3
"""
