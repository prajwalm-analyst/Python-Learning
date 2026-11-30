# Start with word = "Malayalam". Normalize its case, check if it reads the same backward (True/False), 
# and count how many times the letter 'a' appears in it.

word = "Malayalam"

str1 = word.strip()
str2 = str1.lower()

str3 = str2[::-1]
is_palindrome = True
if(str3 != str2):
    is_palindrome = False

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")
    