def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    name = seed_type.capitalize()
    if unit == "packets":
        print(f"{name} seeds: {str(quantity)} {unit} available")
    elif unit == "grams":
        print(f"{name} seeds: {str(quantity)} {unit} available")
    elif unit == "area":
        print(f"{name} seeds: covers {str(quantity)} square meters")
    else:
        print("unknown unit type")
