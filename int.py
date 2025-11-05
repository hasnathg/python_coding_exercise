# Example 1: countdown timer

timer =5
while timer > 0:
    print("Timer left: ", timer)
    timer -=1
else:
    print("timer complete!")


# Example 2: Odd or even check

num = 4
if num % 2 == 0:
    print ("The number is even.")
elif num % 2 == 1:
    print ("The number is odd.")

# Example 3: Sum of first n number

total = 0
for i in range (1,11):
    total +=i
else:
    print ("Sum of 1 to 10 is:", total)

# Example 4: Multiplication table

num = 2
for i in range(1,11):
    print(num, "X", i, "=", num*i)
else:
    print("Table complete!" )

# num = int(input("Enter a number to print its multiplication table: "))

# for i in range(1, 11):
#     print(num, "X", i, "=", num * i)
# else:
#     print("Table complete!")

# Example 5: Guessing game

secret = 7
guess = 0

while guess != secret:
    guess +=1
    print("Guessing ", guess)

else:
    print("Correct! The secret number is", secret)

# Example 6: Find the largest number in a list

numbers = [5,9,2,10,3]
largest =numbers[0]
for num in numbers:
    if num> largest:
        largest = num
else:
    print("The largest number is: ", largest)


# Example 7: Counting occurrences

numbers = [3,1,3,7,5]
count = 0
for num in numbers:
    if num == 3:
        count +=1
else:
    print("3 appears", count, "times")

# Example 8: Simple ATM withdrawal

balance = 50
withdraw = 10
while balance >= withdraw:
    print("Withdrawing ", withdraw)
    balance -= withdraw
else:
    print("No more funds. Remaining balance: ", balance)

# Example 9: Skip numbers divisible by 3

for i in range(1,11):
    if i % 3 ==0:
        continue
    print(i)
else:
    print("Skipped numbers divisible by 3. ")

# Example 10: Factorial calculation

# n = int(input("Enter number: "))
n =5
result = 1
while n> 0:
    result *=n
    n -=1
    
else:
    print ("Factorial is: ", result)



 










