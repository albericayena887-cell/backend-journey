from functools import wraps

def mon_decor(func):

    @wraps(func)
    def wrapps():
        print(f"Before the call de {func.__name__}")
        func()
        print(f"After the call de {func.__name__}")
    return wrapps    


@mon_decor
def salut():
    print("Bonjour Roussel ! ")
salut()