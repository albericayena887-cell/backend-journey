class Year:
    def real(self, name):
        self.name = name

    def annee(self, year):
        self.year = year

    def nic(self, intt):
        self.year += intt        


ob1 = Year()


ob1.real("AYENA ROUSSEL")
ob1.annee(2023)

print(ob1.name)
print(ob1.year)


ob1.nic(23)

print(ob1.year)