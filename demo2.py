# def print_Addition():
#     a=20
#     b=30
#     print(a+b)

# def print_Substraction():
#     a=20
#     b=30
#     print(a-b)

# def print_Multiplication():
#     a=20
#     b=30
#     print(a*b)

# def print_flootdivision():
#     a=20
#     b=30
#     print(a//b)

# print_Addition()
# print_Substraction()
# print_Multiplication()
# print_flootdivision()


# def print_even():
#     if a%2==0:
#         print("even")
# def print_odd():
#     if a%2==1:
#         print("odd")
# a=int(input("enter a number"))
# print_even()
# print_odd()




# def addition(a,b):
#     c=a+b
#     print(c)
# a=int(input("enter a first value"))
# b=int(input("enter a second value"))
# addition(a,b)




# uppercase = lambda text: text.upper()
# print(uppercase("helleoo"))



# words = ["apple", "kiwi", "banana", "fig"]
# check = sorted(words, key=lambda word: len(word))
# print(check)



# words = ["apple", "kiwi", "banana", "fig"]

# check = sorted(
#     words,
#     key=lambda word: len(word),
#     reverse=False
# )

# print(check)


numbers = [23, 15, 42, 31, 18]
result = sorted(numbers, key=lambda n: n % 20)
print(result)