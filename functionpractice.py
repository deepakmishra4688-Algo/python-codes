'''def q1():
    print("hello world")
q1()
'''
'''def q2():
    print("deepak mishra")
    print("lncte")
q2()'''

'''def q3():
    for i in range(1,11):
     print(i)
q3()'''

'''def q4():
    for i in range(1,11):
        print(5,"x",i,"=",5*i)
q4()'''


'''def q5():
    for i in range(2,51,2):
        print(i)
q5()'''

'''def q6():
    for i in range(1,6):
        print("*"*i)
q6()'''


'''def hello():
    print("hello")
def q7():
    hello()
q7()'''


'''def q8():
    for n in range(2,101):
        for i in range(2,n):
            if n%i == 0:
                break
        else:
            print(n)
q8()'''


'''def q9():
    a,b = 0,1
    for i in range (10):
        print(a)
        a,b = b, a+b
q9()
'''



'''def menu():
    print("1. Add 2. Exit")

for i in range(3):
    menu()'''


#parameter and returns

'''def add (a,b):
    return a + b
print(add(2,3))

def square(n):
    return n*n
print(square(4))'''


'''def area (l,w):
    return l*w
print(area(5,3))


def even_odd(n):
    return "even" if n% 2 == 0 else "odd"
print(even_odd(7))


def largest (a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=c:
        return b
    return c
print(largest(3,5,9))

def largest(a, b, c):
    if max(a, b, c):
        print(max(a, b, c))

largest(0, 0, 0)

def largest(a, b, c):
    return max(a, b, c)

result = largest(3, 5, 9)
print(result)  # 9   



def vowel(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count +=1
    return count
print(vowel("Python Education"))

def to_f(c):
    return c*9/5+32
print(to_f(100))


def is_pal(s):
    return s == s[::-1]
print(is_pal("sdfghj"))


def sum_avg(nums):
    total = sum(nums)
    return total , total/len(nums)
print(sum_avg([23,10,30]))'''


'''def digit_sum(n):
    total = 0
    n = abs(n)
    while n>0:
        total += n%10
        n//=10
    return total
print(digit_sum(1234567))'''


'''#POSITIONG ARGUMENTS

def info(name,age):
    print(name,age)
info("aman",67)


info(age=20,name="aman")


def greet(name = "guest"):
    print("hello",name)
greet()


def power (base,exp =2):
    return base ** exp
print(power(7))


def interest(p,t,r =5):
    return p*r*t/100
print(interest(1234444,3))


def bill(amount, tax = 18):
    return amount + amount * tax/100
print(bill(500))


def student(name,roll,branch):
    print(name,roll,branch)
student("aman",branch ="ds",roll = 45)

#keywoard only after star ke baad wala parameter naam se hoi dena padta hain

def connect(host,*,port):
    print(host,port)
connect("localhost",port = 3306)


#position only

def divide(a,b,/):
    return a/b
print(divide(10,2))


#defalut none

def add_item(item,box = None):
    if box is None:
        box = []
    box.append(item)
    return box
print(add_item(1))
print(add_item(4))   


# 1. Basic function (no parameters, no return -> returns None)
def show_store_banner():
    print("=== Welcome to ApnaStore Backend ===")

# 2. *args + return (kitne bhi items ke prices jodna)
def calculate_cart_total(*prices):
    return sum(prices)

# 3. Positional + Default + Keyword arguments + return
def apply_charges(subtotal, discount_percent=0, delivery_fee=40):
    discount = subtotal * (discount_percent / 100)
    final_amount = (subtotal - discount) + delivery_fee
    return round(final_amount, 2)

# --- Usage ---
show_store_banner()

cart_total = calculate_cart_total(499, 1299, 250)  # *args use hua
print("Subtotal:", cart_total)

# Keyword + Default argument use karke call kiya
final_bill = apply_charges(cart_total, discount_percent=10)
print("Final Payable: ₹", final_bill)


def show (*args):
    for a in args:
        print(a)
show(1,2,3)

def count(*args):
    return len(args)
print(count(1,2,3))

def total(*num):
    return sum(num)
print(total(1,2,3,4))



def keys(**kwargs):
    for k in kwargs:
        print(k)
keys(a = 1,b = 2)


def biggest(*nums):
    big = nums[0]
    for n in nums:
        if n > big:
           big = n
    return big
print(biggest(4,7,9,537,363,6372,29))


#studnt details
def details(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}:{v}")
details(name = "aman",branch = "ds")

def evens(*nums):
    return[n for n in nums if n % 2 == 0]
print(evens(1,2,3,4))

def mix(title,*args,**kwargs):
    print(title,args,kwargs)
mix("data",1,2, x = 3)


def add3(a,b,c):
    return a+b+c
print(add3(*[1,2,3]))

def profile(name,age):
    print(name,age)
profile(**{"name": "aman","age": 20})

def q1():
    x = 5
    print(x)
q1()



college = "lncte"
def q2():
    print(college)
q2()

x = 10
def q3():
    x = 20
    print("local:",x)
q3()
print("global:",x)


def q4():
    secret = 1
q4()
try:
    print(secret)
except NameError as e:
    print(e)

counter = 0
def q5():
    global counter
    counter += 1
q5()
print(counter)


balance = 5000
def deposit (amt):
    global balance
    balance += amt
deposit(50000000000000)
print(balance)


def withdraw(amt):
    global balance
    if amt <= balance:
        balance -= amt
    else:
        print("balance kam hai")
withdraw(3456)
print(balance)


def q8():
    count = 0
    def inner():
        nonlocal count
        count += 1
    inner()
    print(count)
q8()


level = "global"
def q9():
    mid = "enclosing"
    def inner():
        low = "local"
        print(level,mid,low)

    inner()
q9()

def increase(c):
    return c+1
c = increase(9)
print(c)'''
#Lamda

#square

square = lambda x : x*x
print(square(9))


#add

add =lambda a,b : a+b
print(add(3,7)) 


#cube

cube = lambda x : x**3
print(cube(7))


#even check

is_even = lambda x : x%2 == 0
print(is_even(5))

#big number

bigger = lambda a,b: a if a>b else b
print(bigger(88,836))


#last character

last = lambda s: s[4 :-11]
print(last("pythondhusgfsdkgdvfd"))


#full name

full = lambda f,l : f +" "+ l
print(full("deepak","mishra"))

#positive negative an dzero

sign = lambda n : "positive" if n>0 else "negative" if n < 0 else "zero"
print(sign(-2))

#tuple sort

pairs = [(1,30),(2,10),(3,20)]
pairs.sort(key = lambda p: p[1])
print(pairs)

#student sort

students =[{"name": "A","marks": 70},{"name": "B","marks": 90}]
print(sorted(students,key = lambda s: s["marks"]))


#map ,filter ,sorted

nums = [1,2,3,4]
words = ["python","sql","madam","tableau","level"]












