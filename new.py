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


'''
email = "USER@MAIL.COM"
print(email.lower().strip())


role = "admin"
active = "True"
print(f"Role : {role} | Active : {active}")



nums = [10, 20, 30]
nums[1] = 25          # 20 ko badal kar 25 kar diya
nums.append(40)       # end mein 40 add kiya
nums.insert(0, 5)     # index 0 (start) par 5 daala
removed = nums.pop()  # last item (40) hataya aur save kiya
nums.remove(25)       # value 25 dhoondh kar hataya
print(nums)           # [5, 10, 30]

nums = [3,4,5,6,78,863,21,12,334,567]
nums[1] = 748
nums.append(353553)
nums.insert(3,222)
remove = nums.pop()
nums.remove(12)
print(nums)'''

matrix = [
    [1,2,3,4],
    [5,6,7,8]
]

print(matrix[0],
matrix[0][1],
matrix[1][2])


for row in matrix:
    for items in row:
        print(items)

a = [1, 2]
b = a          # yeh copy nahi hai, same list ka doosra naam hai
b.append(3)
print(a)       # [1, 2, 3] — a bhi badal gaya!



a = [2,4,5,6,7]
b = [3,5,6,7,8]
c = a.copy()
c.append(9)
c.pop()
c.insert(3,8)
c.remove(8)
combined = a + b
b.extend(c)
print(b)
print(combined)
print(c)
print(a)

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(combined)  # Output: [1, 2, 3, 4, 5, 6]


list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
print(list1)  # Output: [1, 2, 3, 4, 5, 6]

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = [*list1, *list2]
print(combined)  # Output: [1, 2, 3, 4, 5, 6]

list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = [x for lst in (list1, list2) for x in lst]
print(combined)  # Output: [1, 2, 3, 4, 5, 6]


'''Use + for a simple, readable new list.
Use extend() to modify the original list in place.
Use * unpacking for concise merging of multiple lists.
Use list comprehensions for conditional or transformed merging.'''


'''#list comprehension
nums = [2,3,4,5,6]
double = [n*2 for n in nums]
print(double)


def second_largest(nums):
    first = second = nums[0]
    for n in nums:
        if n > first:
            second = first
            first = n
        elif n > second:
            second = n
    return second
print(second_largest([10,20,5]))
print(second_largest([-5,-2,-9]))
print(second_largest([5,5,3,3,-2,-7]))'''


grid = [[10, 20], [30, 40]]
for rows in grid:
    for items in rows:
        print(items)





grid = [[10, 20], [30, 40]]
grid[0].append(50)   # first row me add
grid[1].append(60)   # second row me add
for rows in grid:
    for items in rows:
        print(items)


grid = [[10, 20], [30, 40]]
for rows in grid:
    rows.append(99)
    rows.insert(2,4)
    for items in rows:
        print(items)






