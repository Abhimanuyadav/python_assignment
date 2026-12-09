# Q1.

# numbers = [5,12,7,19,4,25]

# print("First:", numbers[0])
# print("Last:", numbers[-1])


# Q2.

# colour = ["red","blue","green","yellow"]
# print(colour[2])


# Q3.

# item = ["bread","rice","pasta","soup","salad"]
# print(item[-2])


# Q4.

# scores = [60,75,80,90,]
# scores[1] = 85
# print(scores)

 
#Q5

# number = [3,6,9,12,15,18]
# print(number[:3])



# Q6.

# letters = ["a","b","c","d","e"]
# print(letters[2:])


# Q7.

# num = [2,4,6,8,10,12,14]
# print(num[::2])


# Q8.

# items = ["p","y","t","h","o"]
# print(items[::-1])


# Q9.

# num = [5,10,15]
# num.append(20)
# print(num)


# Q10.

# num = [1,2,3]
# num.extend([4,5])
# print(num)


# Q11.

# check = [4,2,4,7,4,9]
# print(check.count(4))


# Q12.

# num = [8,3,10,1,6]
# num.sort()
# print(num)


# Q13.

# num = [
#     [11,12,13],
#     [21,22,23]
# ]
# print(num[1][0])



# Q14.

row = int(input("Enter the no. of row"))
col =  int(input("Enter the no. of col"))
matrix = []
for i in range(row):
    lst = []
    for j in range(col):
        element = int(input(f"Enter element at {i,j}:"))
        lst.append(element)
    matrix.append(lst)

for i in range (row):
    for j in range (col):
        print(matrix[i])
    print()

