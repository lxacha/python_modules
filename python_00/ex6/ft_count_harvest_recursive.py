def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def decount(current):
        if current > days:
            print("Time to harvest !")
            return
        print(f"Day {current}")
        decount(current + 1)
    decount(1)
