# Q1.
# def show_city():
#     city = "Ahmedabad" 
#     print(city)

# show_city()


# Q2.
# school = "Swaminarayan University"  

# def display_school():
#     print(school)  
# display_school()


# Q3.
# if True:
#     status = "Active"

# print(status)


# Q4.
# for num in range(5):
#     pass

# print(num)

# Q5.
# Scope: Scope means where a variable can be accessed or used in a program.
# Scope = Where can I use the variable?

# Lifetime = How long does the variable exist?
# Lifetime: Lifetime means how long a variable exists in memory during program execution.


# Q6.
# value = 100
# def test():
#     value = 200
#     print(value)
# test()
# print(value)
# output:
#        200
#        100

#Q7.
# clicks = 0
# def click():
#     clicks += 1
# # out = Not exucut


# Q8
# name = "Asha"
# def show():
#     print(name)
#     name = "Ravi"
# show()  didn't used nonlocal, unbound local error as print is written before assignment


# Q9.
# def out():
#     value=1
#     def inner():
#         nonlocal value

#     inner()
# out()

#10.
# def list():
#     l = [1,2,3]
#     return
# data = list()

# print(data)
# data.append(4)
# print(data)

# 11.
# def outer():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         return count
#     return inner
# counter = outer()
# print(counter())
# print(counter())


 
#Q12.
x = 1
def outer():
    x = 2
    def inner():
        x = 3
        print(x)
    inner()
    print(x)
outer()
print(x)

