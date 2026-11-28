# Indentation refers to the spaces at the beginning of a code line.
# Where in other programming languages the indentation in code is for readability only, the indentation in Python is very important.
# Python uses indentation to indicate a block of code.

if 5 > 2:
  print("Five is greater than two!")

# Python will give you an error if you skip the indentation:

# The number of spaces is up to programmer, the most common use is four, but it has to be at least one.


if 5 > 2:
 print("Five is greater than two!") 
if 5 > 2:
        print("Five is greater than two!")

# You have to use the same number of spaces in the same block of code, otherwise Python will give you an error:

#- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -#

# Comments in Python start with a #, and Python will render the rest of the line as a comment.

#This is a comment.
print("Hello, World!")