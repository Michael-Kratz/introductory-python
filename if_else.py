#If else statements
# Execute some Logic or instructions if (and only IF) the condition it's met
# We can catch with an else in case that the condition doesn't match
# Equals: a == b
# Not Equals: a != b
# Less than: a < b
# Greater than: a > b
# Less than or equal to: a <= b
# Greater than or equal to: a >= b
age = 12

if age < 100:
    if age < 21:
        print("You're a minor without access!")
    else:
        print("You're young")
elif age == 100:
    print("Congratuletions, you got to live a century!")
else:
    print("Sorry, you're getting old!")

# Exercise
x = 8
y = 8
if x >= y:
    print("Hello")
else:
    print("Welcome")


x = "Hello"
y = "hello"

if x == y:
    print("It's the same word")
else:
    print("It's a different word")