class Book:
    def __init__(self, title, page, year):
        self.title = title
        self.page = page
        self.year = year

    def __add__(self, other):
        if isinstance(other, Book):
            return self.page + other.page
        if isinstance(other, int):
            return self.year + other


    def __eq__(self, other):
        return self.year == other.year
            


    def __len__(self):
        return self.page



bo1 = Book("reverend", 345, 2020)
bo2 = Book("Insanity", 235, 2025)

print(len(bo1))
print(bo2 + 5)
print(bo2 + bo1)
print(bo2 == bo1)

#print(bo1.year)