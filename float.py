# Example 1: converting celsius to fahrenheit

# celsius = int(input("Enter the temperature: "))
celsius = 37
fahrenheit = (celsius *9/5)+32
if fahrenheit>98:
    print("The temperature in Fahrenheit is", fahrenheit)
else:
    print("Temperature is below normal.")


# Example 2: Convert to nearest round number
price = 19.65
rounded_price = round(price)
if rounded_price>=20:
    print("Rounded price:", rounded_price)
else:
    print("Price rounded down")

# Example 3: Average of test scores
scores = [80.5, 90, 75.5]
total = 0
for score in scores:
    total +=score
else:
    average = total/len(scores)
    print("Average score: ", average)

# Example 4: Tracking bank balance

balance = 100
withdrawal = 15.5
while balance > 20:
    print ("Balance before withdrawal:", balance)
    balance -=withdrawal
else:
    print("Low balance warning. Final balance:",balance)


# Example 5: Converting miles to kilometers

# miles = float(input("Enter distance in miles: "))
miles =5.0
km = miles*1.60934
if km> 8.0:
    print("Distance in km:", km)
else:
    print("Short distance")

# Example 6: Calculating BMI

weight =68.0
height =1.65
bmi =weight/height
if bmi<18.5:
    print("Underweight")
elif bmi<25:
    print("Normal weight")
else:
    print("Overweight")


# Example 7: Simple interest calculation

time =1.0
principal =1000.0
rate =5.0
interest= (time*principal*rate)/100
if interest>0:
    print("Interest earned: ",interest)
else:
    print("No interest earned")

# Example 8: Checking fuel consumption

distance = 120.00
fuel_used = 10.0
mileage = distance/fuel_used
if mileage>=15.0:
    print("Mileage:",mileage,"km per liter.")
else:
    print("Mileage below expected")

# Example 9: Floating-point countdown

value =5.0
while value>0:
    print("Value:",round(value,1))
    value -=0.5
else:
    print("Countdown complete")

# value =5.0
# while value<10:
#     print("Value:",round(value,1))
#     value +=0.5
# else:
#     print("Countdown complete")

# Example 10: Currency conversion

rate =0.92
for usd in range(1,6):
    eur = usd*rate
    print(usd,"USD =",round(eur,2), "EUR")
else:
    print("Conversion complete")





