# Strings are arrays of bytes representing unicode characters. In Python, strings are immutable sequences of Unicode code points.
# strings in Python are surrounded by either single quotation marks, double quotation marks and triple quotation marks (multi-line strings).
# Every character in the string has a 0-based index. the first character has the index o, the second has 1 and so on.
# Length of a string can be found using the len() function. returns the number of characters in string

str1 = "Prajwal"
print(str1)  # Output: Prajwal
print(str1[0])  # Output: P
print(len(str1))  # Output: 7

# Slicing Strings 
# You can return a range of characters by using the slice syntax.
# [start:stop:step] extracts a substring from start upto but not including stop, with an optional step value.
str2 = "Iam learning Python Programming"
print(str2[:3])  # Output: Iam
print(str2[4:12])  # Output: learning
print(str2[13:19])  # Output: Python
print(str2[20:])  # Output: Programming

# Reversing a string can be done using slicing with a step of -1.
str3 = "Python Programming"
print(str3[::-1])  # Output: gnimmargorP nohtyPx

# String Modification
# Strings are immutable, which means they cannot be changed after they are created. but you can create a new string based on 
# modifications of original string

str4 = "Satyanash"
str5 = str4.upper()
print(str5)  # Output: SATYANASH

str6 = str5.lower()
print(str6)  # Output: satyanash

str7 = "   Python   "
str8 = str7.strip()  # Strip() removes leading and trailing whitespace from the string
print(str8)  # Output: Python

str9 = "Python is fun"
str10 = str9.replace("fun", "awesome")  # Replace() swaps matching text with new text
print(str10)  # Output: Python is awesome

str11 = "Hello, World!"
str12 = str11.split(",") #Split() splits te string into a list of substring wherever the secified delimiter occurs
print(str12)  # Output: ['Hello', ' World!']


# Concatenate Strings
# Concatenation is the operation of joining two strings together. In Python, you can concatenate strings using the + operator.
str13 = "Hello"
str14 = "World"
str15 = str13 + " " + str14  # Concatenating with a space
# Note concatenation of a string with a non-string type like a number will result in a TypeError. you need to convert the number to a string first using str() function.
print(str15)  # Output: Hello World

# String Formatting
# String formatting allows you to create strings with dynamic content. Python provides several ways to format strings, including f-strings, the format() method, and the % operator.
name = "Prajwal"
age = 25
# Using f-strings (available in Python 3.6 and later)
formatted_str1 = f"My name is {name} and I am {age} years old."
print(formatted_str1)  # Output: My name is Prajwal and I am 25 years old.

str16 = f"{"text": <15}"
print(str16)  # Output: left aligned with 15 spaces
str17 = f"{"text": >15}"
print(str17)  # Output: right aligned with 15 spaces
str18 = f"{"text": ^15}"
print(str18)  # Output: centered with 15 spaces
str19 = f"{"text":*^15}"
print(str19)  # Output: ****text*****

a,b = 5,10
str20 = f"{a + b =}"
print(str20)  # Output: a + b = 15
score = 95.6789
str21 = f"Your score is {score:.2f}"  # Format to 2 decimal places
print(str21)  # Output: Your score is 95.68

# Escape Characters
# Escape characters are used to represent special characters in strings. They are preceded by a backslash (\).
str22 = "Hello\nWorld"  # \n represents a new line
print(str22)  # Output:
# Hello
# World
print("He said \"Hi\"") # Output: He said "Hi"
# /n newline   /t tab space  \\ literal backslash \' single quote 

# Essential String Methods
# Python provides a variety of built-in string methods that allow you to manipulate and analyze strings.
str23 = "hello world"
print(str23.capitalize())  # Output: Hello world   Converts the first character to upper case
print(str23.upper())  # Output: HELLO WORLD     Converts all characters to upper case
print(str23.lower())  # Output: hello world     Converts all characters to lower case
print(str23.title())  # Output: Hello World    	Converts the first character of each word to upper case
print(str23.count("o"))  # Output: 2     Counts the number of occurrences of a substring
print(str23.find("world"))  # Output: 6     Returns the index of the first occurrence of a substring
print(str23.startswith("hello"))  # Output: True     Checks if the string starts with a specified substring
print(str23.endswith("world"))  # Output: True     Checks if the string ends with
txt = "For only {price:.2f} dollars!"
print(txt.format(price = 49)) #output: For only 49.00 dollars!   Format() method formats the specified value(s) and insert them inside the string's placeholder.
# other string methods include isalnum(), isalpha(), isdigit(), islower(), isupper(), join(), lstrip(), rstrip(), zfill() and many more. 
# You can refer to the official Python documentation for a complete list of string methods and their usage.