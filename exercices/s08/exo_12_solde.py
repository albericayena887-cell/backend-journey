class Compte:
    def __init__(self, name, solde_init):
        self.name = name
        self._solde = solde_init



    @property
    def solde(self):
        return f"{self._solde} FCFA"  

    @solde.setter
    def solde(self, init):
        if init < 0:
            print(" Mauvaise manip ")
        else:
            self._solde += init

ob1 = Compte("AYENA Roussel", 500)


print(ob1.solde)


ob1.solde = 500
print(ob1.solde)


    