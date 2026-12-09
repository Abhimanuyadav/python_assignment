# -------Practice Question-------

#1. Create a list of five numbers and print the first and last elements

# number = [10,20,30,40,50]
# print(number[0])
# print(number[-1])


# 2.Create a list of five names. Update the second name.

# name = ["Nirmal","Aman","krish","Govin","keshav"]
# name[2] = "Abhi"
# print(name)


# 3.Traverse a list of numbers using a for loop and print each number.

# numbers = [10, 20, 30, 40]

# for number in numbers:
#     print(number)


# 4.Add an element using append(), insert(), and extend(). Observe the difference.

# num = [10,20,30,40]
# num.append([50])
# print(num)

# num.insert(1, "5")
# print(num)

# num.extend([60])
# print(num)


# 5.Remove an element using remove() and pop().

# number = [10,20,30,40]
# number.remove(20)
# print(number)

# number.pop()
# print(number)


# 6.Check whether a given value exists in a list using in.

# num = [10,20,30,40]

# print(10 in num)



# 7.Find the length of a list without manually counting its elements.

# number = [10, 20, 30, 40]
# print(len(number))  



# 8.Given a list of ten numbers, print the first five elements using slicing.

# numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# print(numbers[:5])  


# 9.Given a list, print every second element using slicing.

# num = [10,20,30,40,50,60]
# print(num[::2])  


# 10.Reverse a list using slicing without changing the original list.

# num = [1, 2, 3, 4, 5]
# result = num[::-1]

# print(result)  
# print(num)       


# 11.Create a nested list containing three rows of three numbers. Print the middle element.

# num = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# print(num[1][1])  



# 12.Traverse a 2D list using nested loops and print it in row-and-column format

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for row in matrix:
#     for value in row:
#         print(value, end=" ")
#     print()


# 13.Create a 2 × 2 matrix and calculate the sum of all its elements.

# m = [
#     [10, 20],
#     [30, 40]
# ]

# total = 0
# for row in m:
#     for value in row:
#         total += value

# print(total)  




# 14.Create two 2 × 2 matrices and add them using nested loops.

a = [
    [1, 2],
    [3, 4]
]

b = [
    [5, 6],
    [7, 8]
]

result = [
    [0, 0],
    [0, 0]
]

for row in range(2):
    for col in range(2):
        result[row][col] = a[row][col] + b[row][col]

print(result)  