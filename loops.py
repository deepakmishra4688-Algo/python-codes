'''#finite loop hello world 5 times
count = 1
while count <= 5:
    print("Hello world!!", count)
    count +=1

print("after loop, count =",count)


i = 0

while (i <= 2):
    print("kese ni hoga hoga sab hoga",i)
    i += 1



#print number 1 to 5

i = 1
while(i<=5):
    print(i)
    i +=1

i = 7
while (i>=1):
    print(i)
    i -= 1


#mutiplication table of any number "n"

n = int(input("enter number :"))

i = 1
while(i<=10):
    print (n * i)
    i += 1


#if i write with zero so 

n = int(input("enter number :"))

i = 0
while (i<10):
    print(n * (i+1))
    i +=1 '''


#break and continue


i = 1
while (i<10):
    if(i % 6 == 0):
        break
    print(i)
    i +=1

print("outside loop now...")





i = 0
while (i<10):
    if(i%3 == 0):
      i += 1
      continue 
    print(i)
    i +=1
    
    
print("outside loop now...")


#print odd

i = 1

while (i <= 10):
    print(i)
    i += 2

print("outside gye")


i = 1

while (i <= 10):
    if ( i % 2 == 0):
        i += 1
        continue
    print(i)
    i +=1 

print("khatam")

i = 0

while (i < 10):
    i += 1
    if ( i % 2 == 0):
       
        continue
    print(i)
    







