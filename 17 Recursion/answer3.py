#1
#Write a recursive function that accepts a message and a positive integer n. Print the message exactly n times.

# def function(n):
#     if n==0:
#         return
#     print("Hello")
#     return function(n-1)
# function(3)

#2
#Write a recursive function that accepts a positive integer n and prints all even numbers from 2 up to n.

# def even_number(n):
#     if n == 0:
#         return
#     if (n%2)!=0:
#         n = n - 1
#     even_number(n-2)
#     print(n)
# even_number(10)

#3
#Write a recursive function that accepts a positive integer n and returns the sum of all odd numbers from 1 to n.

# def sum_of_odd(n):
#     if n<=0:
#         return 0
#     if n%2==0:
#         n = n - 1
#     sum = n + sum_of_odd(n-2)
#     return sum
# print(sum_of_odd(7))

#4
# Write a recursive function that accepts a non-negative integer number and a digit target. Return how many times the target digit appears in the number.

# def function(n,m):
#     if n == 0:
#         return 0
#     digit = n%10
#     if m == digit:
#         return 1+function(n//10,m)
#     return function (n//10,m)
# print(function(220027,0))

#5
#Write a recursive function that accepts a non-negative integer and returns the product of its digits.

# def function(n):
#     if n==0:
#         return 0
#     if n<10:
#         return n
#     digit = n%10
#     product = digit * function(n//10)
#     return product
# print(function(123))

#6
#Write a recursive function that accepts a non-negative integer and returns its first (leftmost) digit.
# Do not convert the number into a string.

# def function(n):
#     if n == 0:
#         return 0
#     if n < 10:
#         return n
#     return function(n//10)
# print(function(3456789))

#7
# Write a recursive function that accepts a non-negative integer number and a digit target. Return True if the target digit appears in the number. Otherwise, return False.

# def function(n,m):
#     if n<10 and n == m:
#         return True
#     if n<10 and n != m:
#         return False
#     digit = n%10
#     if digit == m:
#         return True
#     return function(n//10,m)
# print(function(4562,1))

#8
#Write a recursive function that accepts a string and returns the number of characters in it.

# count = 0
# def function(n):
#     global count
#     if n == "":
#         return count
#     if n!="":
#         count+=1
#     return function(n[1:])
# print(function("Coding"))

#9
# Write a recursive function that accepts a string and returns the total number of vowels (a, e, i, o, u).

# Assume the input contains lowercase English letters only.

# count = 0
# def function(n):
#     global count
#     if n == "":
#         return count
#     if n[0] in "aeiou":
#         count+=1
#     return function(n[1:])
# print(function("education"))


#10
#Write a recursive function that accepts a string and returns True if it reads the same forward and backward. Otherwise, return False

# def function(n,s,e):
#     if s>=e:
#         return True
#     if n[s]!=n[e]:
#         return False
#     return function(n,s+1,e-1)
# print(function("level",0,len("level")-1))  
    
