class Car:
    _regional= True
    def __init__(self, name, country, cost):
        self.name= name
        self.country= country
        self.cost= cost
    def display(self):
        print(f"Hello!\n  I am a {self.name}, I am also {self.country}, I , and I cost {self.cost}!")
    
    def region(self, value):
        self._regional= value

porshe= Car('Porshe', 'German',  '£1.2 million')

porshe.display()

