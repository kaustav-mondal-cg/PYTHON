# marks = [75, 80, 92, 68]
# names = ["Aarav", "Diya", "Kabir"]
# mixed = ["Saurabh", 25, 85.5, True]

# print(marks)
# print(names)
# print(mixed)



# fruits = ["apple", "banana", "mango", "orange"]

# print(fruits[0])  # apple
# print(fruits[1])  # banana
# print(fruits[3])  # orange
# print(fruits[-1])  # orange
# print(fruits[-2])  # mango



# colors = ["red", "blue", "green"]

# colors[1] = "yellow"

# print(colors)
# # ['red', 'yellow', 'green']



# numbers = [10, 20, 30, 40]

# for number in numbers:
#     print(number)



# numbers = [10, 20, 30, 40]

# index = 0

# while index < len(numbers):
#     print(numbers[index])
#     index += 1



# names = ["Aarav", "Diya", "Kabir"]

# for index in range(len(names)):
#     print(index, names[index])

#-----------------------

# #append()

# numbers = [10, 20]
# numbers.append([30, 40])

# print(numbers)
# # [10, 20, [30, 40]]
#--------------------
# #insert()

# fruits = ["apple", "mango"]

# fruits.insert(1, "banana")

# print(fruits)
# # ['apple', 'banana', 'mango']
#--------------------
# #extend()

# numbers = [10, 20]

# numbers.extend([30, 40])

# print(numbers)
# # [10, 20, 30, 40]
#--------------------
# #append() and extend()

# a = [1, 2]
# a.append([3, 4])
# print(a)  # [1, 2, [3, 4]]

# b = [1, 2]
# b.extend([3, 4])
# print(b)  # [1, 2, 3, 4]

#------------------
# # remove()

# numbers = [10, 20, 30, 20]

# numbers.remove(20)

# print(numbers)
# # [10, 30, 20]

#-----------------
# #pop()

# numbers = [10, 20, 30, 40]

# last_value = numbers.pop()
# print(last_value)  # 40
# print(numbers)     # [10, 20, 30]

# removed_value = numbers.pop(1)
# print(removed_value)  # 20
# print(numbers)        # [10, 30]
#-----------------
#del

# numbers = [10, 20, 30, 40]

# del numbers[1] 
# del numbers[2]

# print(numbers)
# # [10, 30, 40]
#-----------------
# #clear()

# numbers = [10, 20, 30]

# numbers.clear()

# print(numbers)
# # []

#---------------------------------

#sort()  reverse() index() count()

# numbers = [30, 10, 20, 10]

# print(numbers.count(10))
# print(numbers.index(20))

# numbers.sort()
# print(numbers)  

# numbers.reverse()
# print(numbers)  

#-------------------------------------------
#02-12-26

import copy

numbers = [20,30,[10,30],40]
newlist = numbers.copy()
newlist[2][1]=40
print(numbers)
print(newlist)

numbers = [90,50,[10,30],70]
newlist = numbers.copy()
newlist[2]=40
print(numbers)
print(newlist)

numbers = [20,30,[10,30],40]
newlist = copy.deepcopy(numbers)
newlist[2][0]=99
print(numbers)
print(newlist)
