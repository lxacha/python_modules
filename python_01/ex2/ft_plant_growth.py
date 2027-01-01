def growth_factor(height: int, age: int)

    if height < 0:
        height *= -1
    if age < 0:
        age *= -1
    
    factor = age

class plant:

    def __init__(self, name, height, age):
        self.name = name.capitalize()
        self.height = height
        self.age = age
        self.growth_factor = growth_factor(self.height, self.age)

    def show(self):
        print(f"{self.name} : {str(self.height)}cm, {str(self.age)} days old ")

    def age(self)
        

    def grow(self)
