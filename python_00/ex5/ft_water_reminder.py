def ft_water_reminder():
    days_past = input("Days since last watering: ")
    if int(days_past) > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
