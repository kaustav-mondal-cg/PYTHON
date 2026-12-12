#1 Create a dictionary from the given name and age, then print the dictionary. Input:
details = {
    "name" : "Asha",
    "age" : 19
}
print(details)

#2  Given a dictionary and a key, print the value for that key. Input:
details = {'name': 'Ravi', 'city': 'Pune'}
print(details["city"])

#3 Given a dictionary of a product and its price, update the price and print the dictionary. Input:
item = {'item': 'pen', 'price': 10}
item.update({'price': 15})
print(item)

#4 Given a dictionary and a new key-value pair, add the pair and print the dictionary. Input:
info = {'name': 'Mina'}
info.update({"course": "Python"})
print(info)

#5  Given a dictionary and a key, remove that key and its value. Print the updated dictionary. The key is guaranteed to exist. Input:
color = {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
del color["green"]
print(color)

#6 Given a dictionary of subject marks, print each subject and mark on a separate line in the input order. Input:
marks = {'Math': 90, 'Science': 85, 'English': 88}

for subject, score in marks.items():
    print(f"{subject} {score}")

#7 Problem Statement: Given a dictionary and a key that may be missing, print its value. If the key is missing, print Unknown. Input:
info = {'name': 'Arun', 'age': 20}
print(info.get("city","unknown"))

#8 Problem Statement: Given a dictionary of item names and prices, print the total price of all items. Input:
item = {'book': 120, 'pen': 15, 'bag': 500}
print(sum(item.values()))

#9  Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary. Input:
id1 = {'a': 1, 'b': 2}
id2 = {'b': 5, 'c': 3}
result = id1 | id2
print(result)

#10 Given a list of words, count how many times each word appears. Print the word-count dictionary. Input:
fruits = ["apple", "pear", "apple", "mango", "pear", "apple"]
word_count = {}
for fruit in fruits:
    word_count[fruit] = word_count.get(fruit, 0) + 1
print(word_count)

#11 Given a dictionary of students and their marks, print the name and marks of the student with the highest marks. The highest score is unique. Input:
marks = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
top_student = max(marks, key=marks.get)
print(top_student, marks[top_student])

#12 Given a dictionary of students with nested dictionaries of subject marks, print the named student's mark in the requested subject. Input:
info = {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
print(info["Ravi"]["Science"])

#13 Given a dictionary mapping names to unique ID numbers, create and print a new dictionary mapping each ID number to its name. Input:
IDs = {'Asha': 101, 'Ravi': 102, 'Mina': 103}
ids_to_names = {id_num: name for name, id_num in IDs.items()}
print(ids_to_names)

#14  Given a dictionary of products and prices, print the names of all products whose price is at least the given minimum. Print the names in alphabetical order, one per line. Input:
drinks = {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
min_price = 50
matches = sorted(name for name, price in drinks.items() if price >= min_price)
for name in matches:
    print(name)

#15 Given a dictionary of departments and employee lists, print each employee with their department. Print one employee: department pair per line, sorting lines alphabetically by employee name. Input:
students = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
output={}
for keys,value in students.items():
    # print(key,value)
    for name in value:
        # print(f"{name}:{keys}")
        if name not in output:
            output[name]=[]
        output[name].append(keys)
# print(output)
for key,value in sorted(output.items()):
    # print(f"{key}:{" ".join(value)}")
    print(key, end=": ")
    print(",".join(value))