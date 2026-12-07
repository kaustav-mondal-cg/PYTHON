numbers = {"10","20","30","40"}
numbers.remove("20")
print(numbers)

numbers = {"10","20","30","40"}
numbers.discard("99")
print(numbers)

numbers = {"10","20","30","40"}
numbers.pop()
print(numbers)

numbers = {"10","20","30","40"}
numbers.clear()
print(numbers)

numbers = {"10","20","30","40"}
numbers.update(["50","60"])
print(numbers)

numbers = {"10","20","30","40"}
numbers.add("50")
print(numbers)

numbers = {"10","20","30","40"}
print(numbers)




a = {1,2,3,4,5}
b = {2,3,4,9}
print(a.union(b))
print(a | b)
print(a & b)
print(a.intersection(b))
print(a-b)
print(b-a)
print(a ^ b)
print(a.symmetric_difference(b))