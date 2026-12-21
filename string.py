#string 

'''a = "haa"
b = 'hii'


'''


#string is immutable

'''name = "Deepak"'''
#slicing
# start from 0 counting and for back we camn start with -1
'''nameshort = len(name)

nameshort = name[0:3]#start from index 0 all the way till 3(excluding 3)
print(nameshort)
character1 = name[1]
print(character1)'''


'''name = input("enter name :")
print("Good Morning",name)'''

'''letter = """
Dear <|Name|>,
You are selected!
<|Date|>
"""
name = input("enter name: ")
date = input("enter date: ")

filled_letter = letter.replace("<|Name|>",name).replace("<|Date|",date)

print(filled_letter)'''

'''text = "deepak"
index = text.find(" ")
print(index)'''

'''word1 ="i love"
word2 = "python"
#concatenate
print(word1 + " "+word2)

#indexing

print(word2[1])

for ch in word2:
    print(ch)
'''
#operations means slicing


'''word = "Python"

print(word[2:4])
'''



#STRING FORMATTING

#formating ,f string

a = 4
b = 5
sum = a+b

#normal formatting
'''print("language is{}".format("python"))
print("sum of{} & {} is{} ". format(a, b,sum))'''


#index based formatting

print("sum of{1} & {0} is {2}".format(a,b, sum))

#value based formatting

print("value of vars {a} & {b}". format(a=5, b=10))

print("{a}value of vars {a} & {b}". format(a=5, b=10))






