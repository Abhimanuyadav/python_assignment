# # Q-1
# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)

# # # output:-
# # 2
# # 1
# # Stop
# # 1
# # 2


# #Q-2
# def total(n):
#     if n == 0:
#         return 0
#     return n + total(n-1)
# # Not output


# # Q-3
# def count(n):
#     if n == 0:
#         return

#     count(n + 1)
# count(1)    
# # Not output

# #Q-4
# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))
# # OUTPUT:-TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'


# #Q-5
# def countdown(n):
#     if n == 0:
#         print("Done!")
#         return
#     print(n)
#     return countdown(n-1)
# countdown(3)


# #Q-6
# def count_up(n):
#     if n == 5:
#         return
#     print(n)
#     count_up(n + 1)
# count_up(1)


# #Q-7
# def count_sum(n):
#     if n == 0:
#         return 0
#     return n + count_sum(n - 1)

# print(count_sum(n=int(input("ENter a sum of the number:"))))


# #Q-8
# def count_fect(n):
#     if n < 0:
#         print("ValueError")

#     if n == 0 or  n == 1:
#         return 1
    
#     return n * count_fect(n-1)
    
# print(count_fect(1))

# # Biji meathord
# def factorial_iterative(n):
#     if n < 0:
#         raise ValueError("Factorial is not defined for negative numbers.")
#     result = 1
#     for i in range(2, n + 1):
#         result *= i
#     return result

# print(factorial_iterative(5))  # Output: 120


# # Q-9
# def digit_sum(n):
#     if n == 0:
#         return 0
#     return n % 10 + digit_sum(n // 10) 
# print(digit_sum(n=int(input("ENter a Number:"))))


# # Q-10
# def power(n, exponent):
#     if exponent == 0:
#         return 1

#     result = 1
#     for i in range(exponent):
#         result *= n             
#     return result

# print(power(2, 5))

# def power(n, exponent):
#     if exponent == 0:
#         return 1
#     if exponent < 0:
#         print ("ValueError")
#     return n * power(n, exponent - 1)

# print(power(2, 5))


# Q-11.
# a=0
# n=int(input("Enter the number: "))
# def count_digits(n):
#     if n==0:
#         return 1
#     global a
#     a+=1
#     count_digits(n//10)
#     return a
# print(count_digits(n))



# Q-12.
# S=""
# Str=input("Enter a string: ")
# a=1
# def reverse_text(Str):
#     global S
#     global a
#     if len(S)==len(Str):
#         return S
#     S+=Str[len(Str)-a]
#     a+=1
#     return reverse_text(Str)
    
# print(reverse_text(Str))



# Q-13
# n=int(input("Enter a number: "))
# def fibonacci(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return fibonacci(n-1)+fibonacci(n-2)
# print(fibonacci(n))



# Q-14.
# n=int(input("Enter the number: "))

# def max_digit(n,m):
#     if n==0:
#         return m
#     if m<n%10:
#         m=n%10
#     return max_digit(n//10,m)
# print(max_digit(n,0))


# Q15
# x=-10
# total=0
# def sum(x,total):
#     total+=x
#     if x==10:
#         return total
#     return sum(x+1,total)
    
# print(sum(x,total))