#1 Create a tuple containing the numbers 4, 7, and 9, then print the tuple. Input: No input. Output:
num = (4, 7, 9)
print(num)

#2 Given a tuple of four colors, print its first and last elements. Input: ("red", "blue", "green", "yellow") Output:
color = ("red", "blue", "green", "yellow")
print(color[0])
print(color[-1])

#3 Given a tuple of numbers, print the number of elements in it. Input: (12, 5, 8, 20, 3) Output:
num = (12, 5, 8, 20, 3)
print(num[1])

#4 Given a tuple of fruits and a fruit name, print True if the fruit is in the tuple; otherwise print False. Input:
fruits = ("apple", "mango", "pear")
fruit = input("Enter: ")
print(fruit in fruits)

#5  Given a tuple of six numbers, print the elements from index 1 up to, but not including, index 4. Input: (2, 4, 6, 8, 10, 12) Output:
num = (2, 4, 6, 8, 10, 12)
print(num[1:4])

#6 Given two tuples, join them in order and print the resulting tuple. Input:
a = (1,3,5)
b = (2,4)
print(a + b)

#7  Given a tuple and a number, repeat the tuple that many times and print the result. Input:
a = ("ha", "ho")
print(a*3)

#8 Given a tuple of numbers and a target number, print how many times the target appears. Input:
num = (5, 2, 5, 7, 5, 9)
print(num.count(5))

#9 Given a tuple of numbers, print the smallest, largest, and sum of its values, each on a separate line. Input: (14, 3, 9, 6) Output:
num = (14,3,9,6)
print(min(num))
print(max(num))
print(sum(num))

#10 Given a tuple of a person's name, age, and city, unpack the values and print each on a separate line in that order. Input: ("Mina", 21, "Pune") Output:
about = ("Mina", 21, "Pune")
name, age, city = about
print(name)   
print(age)    
print(city)

#11 Given a tuple of numbers, print a new tuple with its elements in reverse order using slicing. Input: (3, 6, 9, 12, 15) Output:
a = (3,6,9,12,15)
print(a[::-1])

#12 Given a tuple of numbers, unpack the first value, the middle values, and the last value. Print them on separate lines. The middle values must be printed as a list. Input: (10, 20, 30, 40, 50) Output:
num = (10, 20, 30, 40, 50)
first, *middle, last = num

print(first) 
print(middle)  
print(last)

#13 Given a tuple of numbers and a value to find, print the index of the value's first occurrence. Input:
num = (8, 4, 6, 4, 2)
print(num.index(4))

#14  Given a tuple of numbers, create and print a new tuple with the value 25 added to its end. Do not change the original tuple in place. Input: (5, 10, 15, 20) Output:
num = (5,10,15,20)
print(num+(25,))

#15 Given two numbers, swap their values using tuple unpacking. Print the swapped values on separate lines. Input:
a = 7
b = 12
a,b=b,a
print(a)
print(b)