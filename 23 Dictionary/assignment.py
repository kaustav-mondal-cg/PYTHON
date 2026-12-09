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
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 | set2)

#7 Given two sets, print their intersection: values that appear in both sets.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 & set2)

#8 Given two sets, print the difference of the first set minus the second set.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 - set2)

#9 Given two sets, print their symmetric difference: values that appear in exactly one of the sets.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print((set1 | set2) - (set1 & set2))

#10 Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error.
set1 = set(map(int, input("Enter set: ").split()))
list1 = list(map(int, input("Enter the list: ").split()))
for num in list1:
    set1.discard(num)
else:
    print(set1)

#11 Given two sets of student IDs, print the number of IDs that are in both sets.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(len(set1 & set2))

#12 Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
print(set1 - set2)
print(set2 - set1)

#13 Given two groups of participants, print the number of unique participants who appear in either group.
set1 = set(input("Enter first set: ").split())
set2 = set(input("Enter second set: ").split())
print(len(set1 | set2))

#14 Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing.
set1 = set(input("Enter first set: ").split())
set2 = set(input("Enter second set: ").split())
print(set1 - set2)

#15 Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values.
set1 = set(map(int, input("Enter first set: ").split()))
set2 = set(map(int, input("Enter second set: ").split()))
set3 = set(map(int, input("Enter third set: ").split()))

result = set()

for num in set1 | set2 | set3:
    count = 0
    if num in set1:
        count += 1
    if num in set2:
        count += 1
    if num in set3:
        count += 1
    if count == 2:
        result.add(num)
else:
    print(result)