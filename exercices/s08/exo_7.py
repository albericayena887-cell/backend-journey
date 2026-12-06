class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

mon_livre = Book("Python Facile", 250)

print(hasattr(mon_livre, "title"))
print(hasattr(mon_livre, "author")) # False



# On ajoute une valeur par défaut qui n'existe pas parmi les attributs
print(getattr(mon_livre, "title"))
print(getattr(mon_livre, "author", "AYENA Roussel")) # On ajoute une valeur par défaut qui n'exitse pas parmi les attributs

# Ici on crée un nouvel attribut 'author' pour l'objet mon_livre
setattr(mon_livre, "author", "DJINIMAKPOZO Brigitte")
print(mon_livre.author) 
print(hasattr(mon_livre, "author")) # True

# Ici il y a eu modification du "title" de l'objet
setattr(mon_livre, "title", "Easy python")
print(mon_livre.title)
print(getattr(mon_livre, "title")) # Easy python

setattr(mon_livre, "year", "2OO6")
print(mon_livre.year)
 
# Liste de tous les objets
print(vars(mon_livre))

delattr(mon_livre, "title")
print(vars(mon_livre))
