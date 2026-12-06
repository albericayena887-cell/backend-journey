class Compscience:
    def __init__(self, name, salary, lang):
        self.name = name
        self.salary = salary
        self.lang = lang


    def program(self):
        print(f"En {self.name}, c'est {self.lang} qui domine.")  

    def gag(self):
        print(f"En {self.name},On peut gagner à peu près {self.salary}FCFA.")


class Devweb(Compscience):
    def __init__(self, name, salary, lang):
        super().__init__(name, salary, lang)


class Cloud(Compscience):
    def __init__(self, name, salary, lang):
        super().__init__(name, salary, lang)


class Cyber(Compscience):
    def __init__(self, name, salary, lang, fan):
        self.fan  = fan
        super().__init__(name, salary, lang)

    def ffan(self):
        print(f" j'ai {self.fan} FCFA")    

obD = Devweb("Developpement web", 500000, "JavaScript")  
obD.program()      
obD.gag()      


obC = Cloud("Devops", 3000000, "PHP")
obC.program()
obC.gag()

obB = Cyber("Cybersecurity", 1000000, "Linux", 4567)
obB.program()
obB.gag()
obB.ffan()