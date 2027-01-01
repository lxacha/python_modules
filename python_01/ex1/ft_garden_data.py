
class plant:

    def __init__(self, name, height, age):
        self.name = name.capitalize()
        self.height = height
        self.age = age
        
    def show(self):
        print(f"{self.name} : {str(self.height)}cm, {str(self.age)} days old ")

def new_plant(name: str, height: int, age: int):
    new_plant = plant(name, height, age)
    new_plant.show()

def ft_garden_data():
    plant1 = plant("sunflower", 20, 400)
    plant2 = plant("banana tree", 1, 348)
    plant3 = plant("gang member cactus", 30, 10)
    print("== Garden plant registry ==")
    plant1.show()
    plant2.show()
    plant3.show()

def main():
    ft_garden_data()

if __name__ == "__main__":
    main()
