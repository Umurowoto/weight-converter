user_weight = input("Enter your weight")
input_weight = input("Enter (L)bs or (K)g: ")

if input_weight.upper() == "L":
    weight = int(user_weight) * 0.45
    print(f"Your weight in kg is {weight}kg")
else:
    weight = int(user_weight / 0.45)
    print(f"Your weight in lbs is {weight}lbs")

