# numbers={10, 20, 30, 20, 40, 10}
# numbers.add(50)
# numbers.remove(20)
# print(numbers)
# print(len(numbers))

# A= {1, 2, 3, 4}
# B= {3, 4, 5, 6}
# print(A|B)
# print(A & B)
# print(B - A)

# numbers= {10, 20, 30, 40}
# numbers.discard(20)
# print(20 in numbers)
# print(50 in numbers)

# marks = [80, 90, 80, 70, 90]
# unique_marks= set(marks)
# print(unique_marks)

nums=[10, 20, 30, 20, 40, 10, 50]
unique_nums= set(nums)
print(unique_nums)
print(30 in unique_nums)
unique_nums.discard(40)
print(unique_nums)
print((len(unique_nums)))