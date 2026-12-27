'''salary = float(input("Enter salary: "))

if salary < 30000:
    tax_rate = 5
elif salary <= 70000:
    tax_rate = 15
else:
    tax_rate = 25

print(f"Final tax rate: {tax_rate}%")'''




'''def evencheck(a,b):
    if a > b:
        a , b = b , a
    for i in range (a , b+1):
        if i%2==0:
         print(i)'''


'''def print_digits(n):
    if n == 0:
        print(0)
        return
    
    while n > 0:
        print(n%10)
        n //= 10

print_digits(312)
'''



'''def count_digits(n):
    n = abs(n)
    if n == 0:
        return 1

    count = 0
    while n > 0:
        count += 1
        n //= 10

    return count

print(count_digits(312))'''


'''def sum_of_digits(n):
    n =abs(n)
    total = 0

    while n > 0:
        total += n % 10
        n //= 10

    return total

print(sum_of_digits(312))'''


'''i = 0
for i in range (1,100):
    if i%3 == 0 and i%5 == 0:
        print(i)'''

'''while True:
    text = input("Enter a number (or 'Quit' to stop) : ")

    if text == "Quit":
        break

    n = float(text)

    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")
'''

'''def calculator (a,b, operation):
    if operation == "+":
       return a + b
    if operation == "-":
           return a - b
    if operation == "*":
           return a * b
    if operation == "%":
           return a % b
    if operation == "/":
           if b == 0:
            return "zero is not divided"
           return a/b
    return "Galat operation"

print(calculator(10,5, "+"))
'''


'''def is_prime(n):
   if n < 2:
        return False

   for i in range(2, n):
     if n % i == 0:
         return False
    
     return True

print(is_prime(12))'''

'''secret = 17

while True:
    guess = int(input("Guess the number: "))

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct")
        break'''
   
def calculate_bill(prices, discount=0):
    subtotal = sum(prices)   
    if discount > 0:
        total = subtotal*(1-discount/100)
    else:
        total = subtotal
    return round(total,2) 
print(calculate_bill([223],96))