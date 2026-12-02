# def temperature_converter():
#     # get input
#     user_input = input("Enter temperature (start with C or F): ")
#
#     # check C or F
#     prefix = user_input[0]
#     number_part = user_input[1:]
#
#     # check prefix
#     if prefix not in ("C", "F"):
#         print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")
#         return
#
#     # 尝试把后面部分转成数字，失败则输入无效
#     try:
#         temp_value = float(number_part)
#     except ValueError:
#         print("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")
#         return
#
#     # 转换计算
#     if prefix == "F":
#         # 华氏转摄氏 C = (F - 32) * 5 / 9
#         celsius = (temp_value - 32) * 5 / 9
#         print(f"{user_input} degrees Fahrenheit is converted to {celsius:.2f} degrees Celsius")
#     else:
#         # 摄氏转华氏 F = C * 9 / 5 + 32
#         fahrenheit = temp_value * 9 / 5 + 32
#         print(f"{user_input} degrees Celsius is converted to {fahrenheit:.2f} degrees Fahrenheit")
#
#
# # 调用函数运行
# temperature_converter()



# strings = ["hello", "world", "python"]


L=[1,2,2,3]
L2=[4,5]
L.append(4)
last_item=L.pop()
index=L.index(2)
count=L.count(2)
L.extend(L2)
comlined_list=L + L2
L.insert(1,2)
L.remove(2)
L.pop(2)