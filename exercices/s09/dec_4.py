from functools import wraps

def decoo(fn):
    @wraps(fn)
    def enveloppe(*args, **kwargs):
        print(f"Before the call of {fn.__name__}")
        resultat = fn(*args, **kwargs)
        print(f"After the call of {fn.__name__}")
        return resultat    
    return enveloppe

def doubler_resultat(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        resultat = fn(*args, **kwargs)
        return resultat * 2
    return wrapper

@decoo
@doubler_resultat
def multiplication(a, b, c):
    return a * b * c

total = multiplication(2, 3, 4)
print(f"La multiplication doublée donne {total}") 