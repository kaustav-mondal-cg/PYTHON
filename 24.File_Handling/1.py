file = open("2.txt", "r", encoding="utf-8")
total = 0
count = 0
for line in file:
    text = line.strip()
    if text != "":
        marks = int(text)
        total += marks
        count += 1
file.close()
print("Total:", total)
if count > 0:
    print("Average:", total / count)
else:
    print("No marks available")



file = open("students.txt", "r", encoding="utf-8")
count = 0
for line in file:
    if line.strip() != "":
        count += 1
file.close()
print(count)