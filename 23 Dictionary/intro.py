student = {"name": "Mina", "age": 21, "city": "Pune"}
print(student["name"])  # Mina
print(student.get("grade"))              # None
print(student.get("grade", "Not given")) # Not given

student.update({"age": 23, "course": "Python"})
print(student)

student["email"] = "mina@example.com"

print(student)