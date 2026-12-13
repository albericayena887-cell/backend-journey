class fileN:
    def __init__(self, name, mode):
        self.name = name
        self.mode = mode

    def __enter__(self):
        print("Ouverture du fichier")
        self.file = open(self.name, self.mode)
        return self.file

    def __exit__(self, exc_type, exc, tb):
        print("Fermeture du fichier")
        self.file.close()   

with fileN("chapter__1.txt", "w") as  fan:
    fan.write("I'am the BEST! ")


print(fan.closed)
