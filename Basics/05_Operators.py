# Arithmetic Operators
print(5 + 3)  # Addition
print(5 - 3)  # Subtraction
print(5 * 3)  # Multiplication
print(5 / 3)  # Division
print(5 % 3)  # Modulus
print(5 ** 3) # Exponentiation
print(5 // 3) # Floor Division

# Comparison Operators
print(5 == 3)  # Equal
print(5 != 3)  # Not equal
print(5 > 3)   # Greater than
print(5 < 3)   # Less than
print(5 >= 3)  # Greater than or equal to
print(5 <= 3)  # Less than or equal to

# Logical Operators
print(5 > 3 and 5 < 10)  # Logical AND
print(5 > 3 or 5 < 10)   # Logical OR
print(not(5 > 3 and 5 < 10))  # Logical NOT

# Assignment Operators
x = 5
print(x)  # Output: 5
x += 3
print(x)  # Output: 8
x -= 2
print(x)  # Output: 6
x *= 2
print(x)  # Output: 12
x /= 3
print(x)  # Output: 4.0

# Bitwise Operators
print(5 & 3)  # Bitwise AND
print(5 | 3)  # Bitwise OR
print(5 ^ 3)  # Bitwise XOR
print(~5)     # Bitwise NOT
print(5 << 1) # Bitwise left shift
print(5 >> 1) # Bitwise right shift

# Membership Operators
x = "Hello"
print('H' in x)  # Output: True
print('h' in x)  # Output: False
print('H' not in x)  # Output: False
print('h' not in x)  # Output: True