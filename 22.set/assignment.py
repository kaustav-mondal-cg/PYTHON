#1  Create a set from the given numbers and print it. Duplicate values should appear only once. Input: 4 2 4 7 Output: {2, 4, 7} (any order)
# numbers = set(map(int, input().split()))
# print(numbers)

# #2 Given a set and a value, print True if the value is in the set; otherwise print False. Input:
# num = {1,3,5,7}
# print(5 in num)

# #3 Given a set and a value, add the value to the set and print the resulting set. Input:

# nums = set(map(int, input().split()))
# val = int(input())

# nums.add(val)
# print(nums)

# #4 Given a set and a value, remove the value if it is present. Print the resulting set. The value is guaranteed to be present. Input:
# nums = set(map(int, input().split()))
# val = int(input())

# nums.remove(val)
# print(nums)

# #5  Given a set, print the number of unique values in it. Input: red blue red green blue Output: 3
# words = set(input().split())
# print(len(words))

# #6 Given two sets, print their union: all values that appear in either set. Input:
# set1 = set(map(int, input().split()))
# set2 = set(map(int, input().split()))

# print(set1 | set2)

# #7 Given two sets, print their intersection: values that appear in both sets. Input:
# set1 = set(map(int, input().split()))
# set2 = set(map(int, input().split()))

# print(set1 & set2)

# #8 Given two sets, print the difference of the first set minus the second set. Input:
# set1 = set(map(int, input().split()))
# set2 = set(map(int, input().split()))

# print(set1 - set2)

# #9 Given two sets, print their symmetric difference: values that appear in exactly one of the sets. Input:
# set1 = set(map(int, input().split()))
# set2 = set(map(int, input().split()))

# print(set1 ^ set2)

# #10 Given a set and a list of values to remove, discard each value if present. Print the remaining set. Missing values must not cause an error. Input:
# nums = set(map(int, input().split()))
# to_remove = map(int, input().split())

# for val in to_remove:
#     nums.discard(val)

# print(nums)

# #11 Given two sets of student IDs, print the number of IDs that are in both sets. Input
# group1 = set(map(int, input().split()))
# group2 = set(map(int, input().split()))

# print(len(group1 & group2))

# #12  Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first. Print each set on its own line. Input:
# set1 = set(map(int, input().split()))
# set2 = set(map(int, input().split()))

# print(set1 - set2)
# print(set2 - set1)

# #13 Given two groups of participants, print the number of unique participants who appear in either group. Input:
# group1 = set(input().split())
# group2 = set(input().split())

# print(len(group1 | group2))

# #14 Given a set of required skills and a set of a candidate's skills, print the missing required skills. Print an empty set if none are missing. Input:
# required = set(input().split())
# candidate = set(input().split())

# print(required - candidate)

# #15 Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values. Input:
# a = set(map(int, input().split()))
# b = set(map(int, input().split()))
# c = set(map(int, input().split()))

# at_least_two = (a & b) | (b & c) | (a & c)
# all_three = a & b & c

# print(at_least_two - all_three)
