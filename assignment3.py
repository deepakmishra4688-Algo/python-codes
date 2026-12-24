'''text = input("enter a string: ")
reverse = ""

for ch in text:
    reverse = ch + reverse

print("yes" if text == reverse else "no")

text = input("Enter a string: ")
print("yes" if text == text[::-1] else "no")



number = [2,3,4,5]
avg = sum(number) / len(number)

print(f"average of list: {avg}")'''


list1 = []
list2 = []

n1 = int(input("list number "))
for i in range(n1):
    list1.append(int(input("list 1 :")))

n2 = int(input("list number "))
for i in range(n2):
    list2.append(int(input("list 2 :")))

result = list1 + list2
result.sort()

print("result =", result)



    
