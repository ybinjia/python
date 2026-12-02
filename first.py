#
# print("hello, world!")
# print("one","two","three")
# print("one","two",sep="-")
# print("hello", end="!")

# age = int(input("enter your age: "))
# height = float(input("Height in metres: "))
# print(age, height)
#
#
# total = (10*2 + 20*3 + 30*4)

# exercise 1
# test1 = float(input(" enter test1 scores:"))
# test2 = float(input(" enter test2 scores:"))
# test3 = float(input(" enter test3 scores:"))
# print("The averafe score is:", (test1+test2+test3)/3)



# num1 = int(input("enter the first number:"))
# num2 = int(input("enter the second number:"))
# print(f'this is sum:{num1 + num2}')
# print(f'this is product:{num1 * num2}')

#
# weight = float(input("Enter your weight in kg:"))
# height = float(input("Enter your height in meters:"))
# # bmi = weight/pow(height, 2)
#
# bmi = weight / (height ** 2)
# print(f'BMI:{bmi:.2f}')




full_name = input("Enter your first and last name: ")

space_index = full_name.find(" ")
first_name = full_name[:space_index].capitalize()
last_name = full_name[space_index + 1:].capitalize()


print(f"Hi {first_name} {last_name}")



