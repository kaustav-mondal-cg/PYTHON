#1  Given a list of numbers, print its first and last items using indexing.

numbers = [12,7,19,4,25]
print("First: ", numbers[0])
print("Last: ", numbers[-1])

#2  Given a list of colors and a position, print the color at that position. Positions start at 0.

colors = ['red', 'blue', 'green', 'yellow']
position = 2
print("Color at position", position, "is", colors[position])

#3 Given a list of foods, print the second item from the end using a negative index.
foods = ["bread", "rice", "pasta", "soup", "salad"]
print(foods[-2])

#4 Given a list of scores, a position, and a new score, replace the item at that position and print the list.
scores = [60,85,80,90]

position = 1
new_score = 85
scores[position] = new_score
print(scores)

#5 Given a list of numbers, use slicing to print its first three items.

num = [3,6,9,12,15,18]
print(num[:3])

#6  Given a list of letters, use slicing to print items from index 2 through the end.

a = ["a","b","c","d","e"]
print(a[2:])

#7 Given a list of numbers, use slicing with a step to print every second item, starting with the first.

num = [2,4,6,8,10,12,14]
print(num[::2])

#8  Given a list of letters, use slicing to print the items in reverse order.
word = ['p','y','t','h','o']
print(word[::-1])

#9 Given a list of numbers and one more number, add the new number to the end with append() and print the list.

num = [5,10,15]
num.append(20)
print(num)

#10 Given two lists of numbers, add all items from the second list to the first using extend().
list1 = [1,2,3]
lists2=[4,5]
list1.extend(lists2)
print(list1)

#11 Given a list of numbers and a target number, use count() to print how many times the target appears.

num = [4,2,4,7,4,9]
a = num.count(4)
print(a)

#12  Given a list of numbers, use the sort() method to arrange them from smallest to largest.

nums = [8,3,10,1,6]
nums.sort()
print(nums)

#13 A nested list holds two rows of numbers. Print the number in the second row and first column.

matrix = [
    [1,2,3],
    [4,5,6]
]
print(matrix[1][0])

#14  Given a 2 × 3 matrix, print the sum of each row on a separate line.

row = int(input("Enter rows: "))
col = int(input("Enyter col: "))
matrix=[]
for i in range(row):
    lst=[]
    for j in range(col):
        element = int(input(f"Enter element at {i,j}: "))
        lst.append(element)
    matrix.append(lst)

for i in range(row):
    for j in range(col):
        print(matrix[i][j], end=" ")
    print()

