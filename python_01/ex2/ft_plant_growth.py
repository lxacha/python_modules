def growth_factor(height: int, age: int):

    if height < 0:
        height *= -1
    if age < 0:
        age *= -1

    age_times_height = age * height
    factor = float(age_times_height % 6)
    if factor == 0:
        factor += 1
    float_fact = float(factor / 4)
    float_fact *= 0.5
    return float_fact


class plant:

    def __init__(self, name, height, age):
        self.name = name.capitalize()
        self.height = height
        self.age = age
        self.growth_factor = growth_factor(self.height, self.age)

    def show(self):
        print(f"{self.name} : {str(round(self.height), 1)}cm, {str(self.age)} days old ")

    def aging(self):
        self.age += 1

    def grow(self):
        self.height += float(self.growth_factor)


def ft_plant_growth():
    plant1 = plant('rose', 20, 10)

    i = 0

    start_height = plant1.height

    print("===Garden Plant Growth===")
    print(f"{plant1.name}: {str(plant1.height)}cm, {str(plant1.age)} days old")
    while i < 7:
        print(f"=== day {str(i)} ===")
        print(f"{plant1.name}: {str(plant1.height)}cm, {str(plant1.age)} days old")
        plant1.aging()
        plant1.grow()
        i += 1
    print(f"Growth this week: {str(plant1.height - start_height)}")


def main():
    ft_plant_growth()

if __name__ == "__main__":
    main()
