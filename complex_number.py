# Example 1: Adding two complex numbers

a = 3 + 4j
b = 2 + 4j
sum_complex = a + b
if sum_complex.imag>0:
    print("Sum:",sum_complex)
else:
    print("No imaginary part.")


# Example 2: Subtracting complex numbers

x = 5 + 3j
y = 4 + 3j
difference = x-y
if difference.real>0:
    print("Difference:",difference)
else:
    print("Negative or zero real part.")


# Example 3: Multiplying complex numbers

num1 = 3 + 4j
num2 = 2 + 5j
product = num1*num2
if product.real<0:
    print("Product:",product)
else:
    print("Real part is non-negative.")

# Example 4: Division with complex numbers

a = 7 + 3j
b = 2 + 1j
result = a/b
# print(result)
if result.imag >0:
    print("Division result:", result)
else:
    print("imaginary part non-positive")


# Example 5: Checking if a complex number is purely real

z= 10+0j
if z.imag==0:
    print("Number has no imaginary part.")
else:
    print("Has an imaginary part.")


# Example 6: Modulus of a complex number

z = 3 + 4j
magnitude = (z.real**2 + z.imag**2)**0.5
print(magnitude)
if magnitude == 5:
    print("Magnitude:",magnitude)
else:
    print("Different magnitude")

# Example 7: Iterating through a list of complex numbers

numbers = [1+2j, 3+4j, 5+6j]
for n in numbers:
    print("Real:", n.real,"| Imaginary:", n.imag)
else:
    print("All numbers printed.")


# Example 8: Complex number comparison by magnitude

complex_list = [2+3j,3+4j,1+1j]
largest = complex_list[0]
for c in complex_list:
    if (c.real**2+c.imag**2)>(largest.real**2+largest.imag**2):
        largest = c
else:
    print("Largest magnitude:", largest)


# Example 9: Creating a sequence of complex numbers

count = 1
z = 1 +1j
while count <=5:
    print ("Complex number:",z)
    z = z+1+1j
    count +=1
else:
    print("Sequence complete.")

# Example 10: Checking if imaginary part is greater than real part

values = [2 + 3j, 4 +2j, 1+5j]
for v in values:
    if v.imag>v.real:
        print(v, "-Imaginary part is greater")
    elif v.imag==v.real:
        print(v,"-Real and imaginary are equal.")
    else:
        print(v, "-Real part is greater.")
else:
    print("comparison complete")


