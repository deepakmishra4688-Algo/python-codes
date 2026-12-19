#operators
#1  arithmetic operators

a = 10
b = 5

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b) #remainder deta hai modulus operator
print(a**b) # finding the power of number like 2 ki power 3= 8
print(a//b)# floor division operator example 10//3=3




#2` comparison operators

'''> , < , >= , <= , == , !='''

print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print(a==b)
print(a!=b)

#3 Assignment operators
c = 10
c += 5  # equivalent to c = c + 5
print(c)

a = 39
a += 89
print(a)

#4 Logical operators
# and , or , not

var = True
print(not var) # not operator reverses the value of variable

print(not(3>90)) 
print(var and True) # and operator returns True if both operands are True

print(var or False) # or operator returns True if at least one operand is True


print((3>2) and (5>3)) # True and True = True
print((3>2) and (5<3)) # True and False = False
print((3<2) and (5>3)) # False and True = False


print((3<2) or (5<3)) # False or False = False