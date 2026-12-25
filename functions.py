#functions


#blocks of satemnt that perform a specific task

'''def hello(): #fxn definition
    print("hello")

hello()#fxn call'''


'''#fxn defination 
def sum (a,b):
    s = a+b
    return s

#function call
ans = sum(3,4)
print(ans)
print(sum(6,9))'''


#calc avg


'''def calc_avg(a,b,c):
    sum = a + b + c
    return sum/3

print(calc_avg(2,4,4))'''

'''def sum(a, b=1):
    return a+b

print(sum(5))'''


#TYPES OF FUNCTIONS

#build-in(print(),input(),type(),range())
#user defined (sum calc_avg)



# LAMDA FUNCTION

'''avg = lambda a,b,c : (a+b+c)/2
print(avg (6,8,9))'''


'''use in high order function'''

#waf to print factorial of "n"

'''
def calc_factorial(n):
    fact = 1
    for i in range (1, n + 1 ):
         fact *= i
    return fact

n = int (input("enter n: "))
print (calc_factorial(n))'''



    






 