#1 Write a recursive function that accepts a positive integer and returns the sum of the digits at even positions, counting positions from the rightmost digit as position 1.

# Example:
# Input: 583246
# Output: 12
# (The digits at even positions from the right are 4, 2, and 8.)


# def count(n):
#     if n == 0:
#         return 0
#     return n%10 + count(n//100)
# print(count(583246))

#2 Write a recursive function that accepts a positive integer and returns the number with its digits in reverse order. Do not convert the number into a string.

# Example:
# Input: 4827
# Output: 7284

# def reverse_order(n):
#     digit_end = n % 10
#     if n == 0:
#         return 0
#     return digit_end * (10 ** (len(str(n)) - 1)) + reverse_order(n // 10)
# print(reverse_order(256783))

#3 Write a recursive function that accepts a string and returns whether it reads the same forward and backward. The function must compare characters recursively without using loops or slicing.

# Example:
# Input: level
# Output: True

# def is_palindrome(s):
#     if len(s) <=1:
#         return True
#     if s[0] != s[-1]:
#         return False
#     return is_palindrome(s[1:-1])
# print(is_palindrome("level"))

#4 Write a recursive function that accepts a string and a character. Return how many times that character appears in the string. Treat uppercase and lowercase characters as different.

# Example:
# Input: programming, m
# Output: 2

# counter=0
# def count_char(word, character):
#     global counter
#     if len(word) == 0:
#         return counter
#     if character == word[0]:
#         counter += 1
#     return count_char(word[1:], character)
# print(count_char("programming", "m"))

# def count(word, character):
#      if not word:
#          return 0
#      if character == word[0]:
#          return 1 + count(word[1:], character)
#      else:
#          return count(word[1:], character)
 
# print(count("programming", "m"))

#5 Write a recursive function that accepts two positive integers and returns their greatest common divisor (GCD). Do not use built-in GCD functions.

# Example:
# Input: 48, 18
# Output: 6


# def gcd(a, b):
#   if b == 0:
#     return a

#   return gcd(b, a % b)

# print(gcd(64, 48))


#7 Write a recursive function that accepts a string and a character. Return a new string with every occurrence of that character removed. Do not use the built-in replace() method.

# Example:
# Input: mississippi, s
# Output: miippi

new_str= ""
def Occurrence(n,m):
    global new_str
    if n=="":
        return new_str
    if n[0]!=m:
        new_str += n[0]
    return Occurrence(n[1:],m)
print(Occurrence("mississippi","s"))
    