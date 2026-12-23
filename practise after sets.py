
# List of tuples: (name, subjects)
info = [
    ("Alice", "Math"),
    ("Bob", "History"),
    ("Charlie", "Biology"),
    ("David", "Business Studies"),
    ("Eva",  "Chemistry"),
    ("Frank",  "English"),
    ("Grace", "English"),
    ("Hannah", " Science"),
    ("Ian",  " Science"),
    ("Julia",  "Math")
]

unique_set = set()
'''for tup in info:
    #print(tup[0])
    unique_set.add(tup[1])
print(unique_set)
'''

'''for name,course in info:
    if(course == "English"):
        print(name)'''

dict = {}

for name,course in info:
    if(dict.get(name) == None):
        dict.update({name:set()})
        dict[name].add(course)
    else:
        dict[name].add(course)


print(dict)




