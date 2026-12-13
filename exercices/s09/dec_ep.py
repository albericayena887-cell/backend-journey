def puissance(n):
    def mult(x):
        return x**n
    return mult
D1 = puissance(3)
D2 = puissance(2)

print(D1(3))
print(D2(3))