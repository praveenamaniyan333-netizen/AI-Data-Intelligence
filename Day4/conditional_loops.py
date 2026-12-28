
# Day 4 – Conditional Statements and Loops

# Exercise 1: Check Even or Odd
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 2: Check Positive, Negative or Zero
number = int(input("\nEnter a number: "))

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# Exercise 3: Find the Largest of Three Numbers
a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("\nLargest:", a)
elif b >= a and b >= c:
    print("\nLargest:", b)
else:
    print("\nLargest:", c)


# Exercise 4: Multiplication Table
number = int(input("\nEnter a number for multiplication table: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# Exercise 5: Sum of Natural Numbers
n = int(input("\nEnter the limit: "))
total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum:", total)

