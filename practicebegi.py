nums = [1,2,3,4]
words = ["python","sql","madam","tableau","level"]


print(list(map(lambda x: x*2, nums)))

print(list(map(int,["1","2","3"])))

print(list(filter(lambda x: x%2 ==0, nums)))


print(sorted(nums,reverse = True))

print(list(map(str.upper,["aman","ravi"])))


print(list(filter(lambda w: len(w) > 5, words)))

print(sorted(words,key = len))

print(list(map(lambda a,b: a+b, [1,2],[3,4])))

print(list(filter(lambda w: w == w[::-1],words)))

st = [("A", 70), ("B", 25), ("C", 90)]
passed = filter(lambda s : s[1] >= 33, st)
ordered = sorted(passed, key = lambda s: s[1], reverse = True)
print(list(map(lambda s: s[0], ordered)))


