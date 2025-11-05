# Example 1: Printing numbers 1 to 5
# Print numbers 1 to 5 using range
for i in range(1, 6):
    print(i)
else:
    print("Done printing.")


# Example 2: Printing even numbers
# Print even numbers from 2 to 10
for i in range(2, 11, 2):
    print(i)
else:
    print("All even numbers printed.")


# Example 3: Checking if a number exists in a range
# Check if 7 is in range 1 to 10
if 7 in range(1, 11):
    print("7 is within the range.")
else:
    print("7 is not within the range.")


# Example 4: Summing numbers using range()
# Sum numbers 1 to 5
total = 0
for i in range(1, 6):
    total += i
else:
    print("Sum is:", total)


# Example 5: Countdown using range()
# Countdown using range
for i in range(5, 0, -1):
    print("Counting down:", i)
else:
    print("Countdown finished.")


# Example 6: Finding multiples of 3
# Print multiples of 3
for i in range(1, 16):
    if i % 3 == 0:
        print(i)
else:
    print("All multiples of 3 printed.")


# Example 7: Generating a range and converting to list
# Convert range to list
numbers = list(range(5))
if numbers:
    print(numbers)
else:
    print("List is empty.")


# Example 8: Using range() in a while loop
# Use range in a while loop
r = range(5)
i = 0
while i < len(r):
    print(r[i])
    i += 1
else:
    print("Iteration complete.")


# Example 9: Checking for empty range
# Check if range is empty
r = range(0)
if len(r) == 0:
    print("Range is empty.")
else:
    print("Range has values.")


# Example 10: Printing squares of numbers
# Print squares of numbers 1 to 5
for i in range(1, 6):
    print(i * i)
else:
    print("Squares printed.")
