# # EX-1
# num = {4,2,4,7}
# print(num)

# # EX-2
# gun = {1,3,5,7}
# print(5 in gun)

# # EX-3
# gun = {2,4,6}
# gun.add(8)
# print(gun)

# # EX-4
# gun = {10,20,30,40}
# gun.remove(20)
# print(gun)

# # EX-5
# color = {"red","blue","red","green","blue"}
# color.count("red")
# print(color)

# # EX-6
# set1 = {1,2,3}
# set2 = {3,4,5}
# print(set1 | set2)
# print(set1.union(set2))

# # Ex-7
# set1 = {2,4,6,8}
# set2 = {1,2,3,4}
# print(set1 & set2)
# print(set1.intersection(set2))

# # EX-8
# set1 = {1,2,3,4}
# set2 = {3,4,5}
# print(set1 - set2)
# print(set1.difference(set2))

# # EX-9
# set1 = {1,2,3,4}
# set2 = {3,4,5,6}
# print(set1.symmetric_difference(set2))
# print(set1 ^ set2)

# # EX-10
# set1 = {5,10,15,20}
# set2 = {10,25}
# print(set1 - set2)
# print(set1 ^ set1)  ### None

# # EX-11
# set1 = {101,102,103,104,105}
# set2 = {103,104,105,106}
# count = 0
# for i in set1:
#     for j in set2:
#         if i == j:
#             # print(count)
#             count += 1
# print(count)

#     # # # BIGI REAT # # # 
# set1 = {101, 102, 103, 104, 105}
# set2 = {103, 104, 105, 106}

# result = set1.intersection(set2)

# print(len(result))

# # Ex-12
# set1 = {1,2,3,4}
# set2 = {3,4,5,6}

# resualt1 = set1 - set2
# resualt2 = set2 - set1

# print(resualt1)
# print(resualt2)

# # EX-13
# set1 = {"Asha", 'Ben' ,"Dev"}
# set2 ={"Ben", "Cara", "Dev", "Eli"}

# result = set1.union(set2)
# print(len(result))               #### Ahiya count direct na lai sakay tehthiy lan() no upyogb karyo chey

# # Ex-14
# set1 = {"Python", "SQL", "Git"}
# set2 ={"Python", "Git", "HTML"}
# result = set1.difference(set2)
# print(result)

#       # # or # # 
# result = set1 - set2
# print(result)      

# # EX-15
# set1 = {1 ,2 ,3 ,4}
# set2 = {2, 3 ,5}
# set3 = {3, 4 ,6}

# result = (set1 & set2) |  (set2 & set3) | (set3 & set1) # # {2,3,4}

# comman_all = set1 & set2 & set3  # # {3}

# result = result - comman_all  # # {2,3,4} - {3}

# print(result)