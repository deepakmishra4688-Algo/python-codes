#methods
'''d.keys() -- returns all keys
d.values() -- returns all values
d.items() --- returns(key,val)pairs
d.get(val) -- returns val acc. to key
d.update(new_item) -- add new items to dict
'''


info = {
    "name" : "deepak",
    "semester" : 5,
    "cgpa" : 9.5,
    "subjects" : ["math","science"],
     3.14 : "PI"
}

'''print(info.keys())
dict_keys = info.keys()'''
dict_vals = list(info.values())

#print(type(dict_keys))

#dict_vals = list(info.values())
#print(info.get("cgpa"))

'''print(info.get("cgpa2"))

print("end of code")'''

info.update(
    {
        "city" : "bhopal"
    }
)
print(info)




