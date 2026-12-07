#1 Create a lambda function that accepts two numbers and returns their sum.

add = lambda x, y: x + y
print(add(10,20))

#2 Create a lambda function that accepts one number and returns its square.

mult = lambda x: x**2
print(mult(6))

#3 Create a lambda function that accepts one number and returns its cube.

mult = lambda x: x**3
print(mult(3))

#4 Create a lambda function that accepts a number and returns "Even" if the number is even, otherwise returns "Odd".

num = lambda x: "Odd" if x%2 != 0 else "Even"
print(num(2))

#5 Create a lambda function that accepts two numbers and returns the greater number

num = lambda x,y: x if x>y else y
print(num(45,32))

#6 Create a lambda function that accepts a temperature in Celsius and converts it to Fahrenheit.

temp = lambda c: ((c *(9/5)) +32)
print(temp(32))

#7 Create a lambda function that accepts a string and returns the number of characters in it.

s = lambda string: len(string)
print(s("Python"))

#8 Create a lambda function that accepts a string and returns the string in uppercase.

z = lambda string: string.upper()
print(z("hello world"))

#9 Create a lambda function that accepts a non-empty string and returns its last character.

z = lambda string: string[-1]
print(z("Coding"))

#10 Create a lambda function that accepts the original price and discount percentage. Return the final price after applying the discount.

z = lambda Original,Discount: Original - (Original * Discount / 100)
print(z(1000,10))