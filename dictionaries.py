# student= {
#     "name": "Abhipsa",
#     "age": 19,
#     "branch": "CSE (AI & ML)" 
# }
# print(student)
# print(student["name"])
# print(student["age"])

student= {
    "name": "Abhipsa",
    "age": 19,
    "college": "Ghani Khan Choudhury Institute of Engineering and Technology",
    "branch": "CSE (AI & ML)"
}

print(student["name"])
student["year"]= 2
student["semester"]= 3
student["subject"]= "Python"
student["subject"]= "Data Structures"
student.pop("year")

for key in student:
    print(key)
for value in student.values():
    print(value)
for key, value in student.items():
    print(key, ":", value)