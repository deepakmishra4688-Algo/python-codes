'''# lists mutable sequence of values

marks = [98,99,45,65,78,78,68] 
marks[2] = 70
print(marks[5:len(marks)])
print(marks[0:5])'''

#slicing

#str[str idx : end index]



#LIST FUNCTION

'''l.append(val) add 1 element in last
l.insert(idx,val)  insert at IndexError
l.sort() arranges in asc order
l.reverse() reverse order
 '''
'''num = [12,14,54,67,86,98]
num1 = [2,67,54,223,890,5,0,86,99,34,52,48]
num.append(100)
print(num)

num.insert(2,49)
print(num)

num1.sort()
print(num1)

num.reverse()
print(num)'''

#LIST LOOP

nums = [3,5,6,7,8,9,89,33,13]

x = 89
idx = 0

for val in nums:
    if(val == x):
        print(f"{x} found at idx = {idx}")
        break
    idx += 1


    

