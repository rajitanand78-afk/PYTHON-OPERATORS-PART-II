print("WELCOME TO OUR BMI CALCULATOR!!\n")
weight=float(input("ENTER YOUR WEIGHT IN KG: "))
height=float(input("ENTER YOUR hEIGHT IN METERS: "))

bmi=weight/(height**2)
print("\nYOUR BMI IS\n",bmi)

if bmi<=18.5:
    print("YOUR ARE UNDERWEIGHT.")
elif bmi<=24.9:
    print("YOUR WEIGHT IS NORMAL.")
elif bmi<=29.9:
    print("YOU ARE OVERWEIGHT.")
elif bmi<=39.9:
    print("YOU ARE OBESE.")
else:
    print("YOU ARE EXTREMLY OBESE")                


