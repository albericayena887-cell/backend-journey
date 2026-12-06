class Team:
    members = []                        # Bad: every Team shares this one list

    def add(self, name):
        self.members.append(name)

a, b = Team(), Team()
a.add("Linus")
b.add("Ada")
print(a.members)                        # ['Linus', 'Ada']   (both teams share the list!)
print(b.members)                        # ['Linus', 'Ada']
print(a.members is b.members)           # True



"""
• Vous mettez un paramètre après self uniquement si
 la donnée doit être choisie par vous dès la création (comme le nom d'une planète : Planet("Earth")).
• Vous ne mettez rien après self si 
la donnée a toujours la même valeur de départ pour tous les objets (comme une liste vide [], un score à 0 ou un statut False).

"""