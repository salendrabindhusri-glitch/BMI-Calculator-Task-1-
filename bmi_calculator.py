def main():
    print("Welcome to the BMI Calculator!\n")
    weight = float(input("Enter your weight in kilograms: "))
    height = float(input("Enter your height in meters: "))
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 24.9:
        category = "Normal weight"
    elif bmi < 29.9:
        category = "Overweight"
    else:
        category = "Obese"
    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"Category: {category}")
if __name__ == "__main__":
    main()
