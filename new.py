'''name = str(input("enter your name :"))
age = int(input("enter your age :"))
print(f"Hello,{name}! Next year you will be {age +1}.")


city  = "bhopal"
temp = 23
print (f"weather in {city} : {temp}C")


user = input("enter name")
print(f"Welcome {user}!")

item = "chai"
price = 15
print(f"1 {item} costs {price * 2} for 2 cups\nThank you!")



for attempt in range (1,5):
    if attempt == 2:
        continue
    if attempt == 4:
        break
    print(f"checking attempt {attempt}")'''


#Beginner: Write a for loop using range() to print 1, 2, 3, 4, 5.

'''for attempt in range(1,6):
    print(attempt)'''


#Beginner: What does range(2, 8, 2) produce?
'''for i in range(2,8,2):
    print(i)'''
#output = 2,4,6

#Intermediate (Output prediction): 
# In the attempt example above, 
# why doesn’t Checking attempt 4 print?

#beaacuse range are end at 4 so break can 
# check only 3,break: Poora loop band karke bahar nikal jao (exit).

'''Intermediate (Debugging): Fix this infinite loop in 1 line:

Python
n = 3
while n > 0:
    print(n)'''

'''retries = 0
while retries < 3:
    retries += 1
    print(f"Retry #{retries}")'''

#Interview question: When would you choose for over while in a backend service?
#no  idea this quetion explain in highlish and english so i answer this




