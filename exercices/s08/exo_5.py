class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number

class Dog3:
    # __init__ is a special method that is ran only once when an object is instanciated (created). We can setup our object data in here
    def __init__(self, first_name, last_name, breed, owner):
        self.first_name = first_name
        self.last_name = last_name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("Whoof whoof")

    def get_full_name(self):
        return self.first_name + " " + self.last_name

owner = Owner("Danny", "122 Springfield Way, Uk", "8888 888 888")
scottyDog = Dog3("Bruce", "Biggs", "Scottish Terrier", owner)
print(scottyDog.owner.name)