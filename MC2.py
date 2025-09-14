x = int(input("Enter a first value:"))
y = int(input("Enter a second value:"))

#Convencional if-else
if x == y:
    print("They're the same")
else:
    print("They're different")

#Short hand if-else (Ternary Operators or Conditional Expressions)
print("They're the same") if x == y else print("They're different")