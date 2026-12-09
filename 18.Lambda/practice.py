# Create a lambda function to multiply two numbers.
# check = lambda a,b : a*b
# print(check(4,5))


# Create a lambda function to calculate the cube of a number.

# check = lambda num : num**3
# print(check(3))

# Create a lambda function to check whether a number is positive or negative.

# check = lambda x : "positive" if x>0 else "negative"
# print(check(2))

# Create a lambda function to find the smaller of two numbers.

# check = lambda x,y : x if x<y else y
# print(check(2,3))

# Create a lambda function to calculate the area of a rectangle.

# check = lambda length , breath : length * breath
# print(check(3,5))



# Create a lambda function to convert a string into lowercase.

# check = lambda  hello : hello.lower()
# print(check("FCGYUGHIOGGHUGHH"))


# Create a lambda function to check whether a character is a vowel.

# check = lambda sarkar  : 'vowei' if sarkar in  "aeiou" else 'not vowel'
# print(check('i'))


# Use map() and lambda to convert every character of "coding" into uppercase.

# check = lambda coding: coding.upper()
# print(check("coding"))


# Use filter() and lambda to extract vowels from "programming".


word="Programming"
check = filter(lambda ch:ch in "aeiouAEIOU",word)
print(check)
print("".join(check))