
# BMI Calculator and Interpretation

# Get user input
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

# Calculate BMI
bmi = weight / (height ** 2)

# Interpret BMI
if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

# Print the results
print(f"Your BMI is: {bmi:.2f}")
print(f"Your BMI category is: {category}")
