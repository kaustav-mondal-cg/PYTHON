#1 Create a list of five numbers and print the first and last elements.

numbers = [1,2,3,4,5]
print(numbers[0])
print(numbers[-1])

#2 Create a list of five names. Update the second name.

names = ["A","B","C","D","E"]
names[1]="Z"
print(names)

#3 Traverse a list of numbers using a for loop and print each number.

numbers = [10, 20, 30, 40, 50]
for number in numbers:
    print(number)

#4 Add an element using append(), insert(), and extend(). Observe the difference.

num1 = [1,2]
num1.append([3,4])
print(num1)  # [1, 2, [3, 4]]

num2 = [1,2]
num2.insert(1, [3,4])
print(num2)  # [1, [3, 4], 2]

num3 = [1,2]
num3.extend([3,4])
print(num3)  # [1, 2, 3, 4]

#5 Remove an element using remove() and pop().

numbers = [10, 20, 30, 40, 50]
numbers.remove(20)
print(numbers)
numbers = [10, 20, 30, 40, 50]
numbers.pop(0)
print(numbers)

#6 Check whether a given value exists in a list using in.

numbers = [10, 20, 30, 40, 50]
if 40 in numbers:
    print("Yes")
else:
    print("No")

#7 Find the length of a list without manually counting its elements.

numbers = [10, 20, 30, 40, 50]
print(len(numbers))

#8 Given a list of ten numbers, print the first five elements using slicing.

numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[0:5])

#9 Given a list, print every second element using slicing.

numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[::2])

#10 Reverse a list using slicing without changing the original list.

numbers = [1,2,3,4,5,6,7,8,9,10]
print(numbers[::-1])

#11 Create a nested list containing three rows of three numbers. Print the middle element.
lists = [[1,2,3],[4,5,6],[7,8,9]]
print(lists[1][1])

#12 Traverse a 2D list using nested loops and print it in row-and-column format.

lists = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for row in lists:
    for col in row:
        print(col,end=" ")
    print()

lists = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]
for row in range (len(lists)):
    for col in range (len(lists[row])):
        print(lists[row][col],end=" ")
    print()

#13 Create a 2 × 2 matrix and calculate the sum of all its elements.
matrix = [
    [1,2],
    [3,4]
]
sum = 0
for row in matrix:
    for col in row:
        sum = sum + col
    print(sum)

#14 Create two 2 × 2 matrices and add them using nested loops.

