def add_numbers(a, b):
    """Adds two numbers and returns the sum."""
    return a + b

def perform_operation(num1, num2, operation):
    """Performs a specified arithmetic operation on two numbers."""
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2
    else:
        return "Invalid operation"

# Using the custom functions
result_add = add_numbers(5, 7)
print(f"Sum using add_numbers: {result_add}") # Output: 12

result_calc = perform_operation(15, 5, "divide")
print(f"Result of division: {result_calc}") # Output: 3.0

#

def create_record():
    print("Create DB Single Record & created")
create_record()
create_record()


def create_record():
    print("Delete DB Record")
numbers = 5 + 5
print(numbers)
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


create_record()

def create_record():
    print(abs(-9))  # 7
    print(abs(-99))  # 7
print(round(3.14159, 33))  # 3.14
print(sum([1, 2, 3, 4, 4,5,]))  # 10
print(max(10, 20, 5, 40))  # 20
print(pow(2, 4))  # 16
create_record()



def function_to_delete():
  print("This function will be deleted.")

function_to_delete()

# Delete the function
del function_to_delete

#function_to_delete()

def adding_numbers(x, b):
    return x + b
output = adding_numbers(5, 6)
print(output)

def update_values(output, g):
    return output + g
output = update_values(output, 100000)
print(output)

# Perform the initial addition
first_sum = 5 + 10 # first_sum is now 15

# Define a function that accepts a number
def add_twenty(number):
  final_result = number + 20
  print(f"The final result is: {final_result}")

# Call the function, passing the first sum as the argument
add_twenty(first_sum)



# Perform the initial addition
first_sum = 5 + 10 # first_sum is now 15

# Define a function that accepts a number
def add_twenty(number, first_sum):
  final_result = number + first_sum
  print(f"The final result is: {final_result}")
output = add_numbers(85, first_sum)
print(output)
# Call the function, passing the first sum as the argument
#add_twenty(first_sum)
