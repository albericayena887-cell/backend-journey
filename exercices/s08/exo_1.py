class Car:


    def __init__(self, model, year, color):
        self.model = model
        self.year = year
        self.color = color

    def belle(self):
        return f"The {self.color} on this {self.model} is beautiful" 

    def anne(self):  # methode
        return f"Je l'ai acheté en {self.year}"

    def plus(self):
        self.year += 1    

my_car = Car("Ferrari", 2026, "Blue")  # objet
#print(my_car.belle())    
print(my_car.anne())   
print(my_car.year)   
    