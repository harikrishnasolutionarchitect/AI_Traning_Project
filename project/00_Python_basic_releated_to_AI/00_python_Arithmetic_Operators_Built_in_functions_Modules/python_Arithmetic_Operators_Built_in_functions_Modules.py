print('#-------- Arithmetic Operators----------')

# Addition
result_add = 10 + 5  # 15
print(result_add)

# Subtraction
result_sub = 10 - 5  # 5
print(result_sub)

# Multiplication
result_mul = 10 * 5  # 50
print(result_mul)

# Division (float result)
result_div = 10 / 3  # 3.333...
print(result_div)

# Floor Division (integer result, rounds down)
result_floor_div = 10 // 3  # 3
print(result_floor_div)

# Modulus (remainder of division)
result_mod = 10 % 3  # 1
print(result_mod)

# Exponentiation (power)
result_exp = 2 ** 3  # 8 (2 to the power of 3)
print(result_exp)

print('------------------ Built-in Functions ------------')

print(abs(-7))  # 7
print(round(3.14159))  # 3.14
print(sum([1, 2, 3, 4]))  # 10
print(max(10, 20, 5))  # 20
print(pow(2, 4))  # 16

print('------------------ EOD - Built-in Functions ------------')



print('------------------ Modules ------------')

import math

print(math.sqrt(25))  # 5.0 (square root)
print(math.log(10))  # Natural logarithm
print(math.sin(math.pi / 2))  # Sine of 90 degrees (in radians)
print(math.ceil(4.2))  # 5 (rounds up)
print(math.floor(4.8))  # 4 (rounds down)


print('------------------ EOD - Modules ------------')

print('------------------ Custom Arithmetic Functions ------------')
def calculate_area_rectangle(length, width):
    return length * width

area = calculate_area_rectangle(5, 8)
print(f"The area of the rectangle is: {area}")  # The area of the rectangle is: 40

print('------------------ EOD - Custom Arithmetic Functions ------------')


def add_nubmers(n1, n2):
    return n1 + n2

output = add_nubmers(1, 3)
print(output)

def Subtraction_numbers(x, y):
    return x - y 

output = Subtraction_numbers(10, 5)
print(output)

def Multiplication(x, y):
    return x * y 
output = Multiplication(10, 5)
print(output)