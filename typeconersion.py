#TYPE CONVERSION
#casting
a = 10
b= 30.76865
sum = int(a+b)
print(sum)
print(type(sum))

#conversion
ans2 = 3+4.986
print(ans2, type(ans2))


val = int("5746")

val2 = float("3.14")
print(val2, type(val2))
print(type(val))

val = bool(-12)
print(val, type(val))

# 1. String -> int (math ke liye)
age = int(input("Apni age likho: "))
print("Agle saal:", age + 1)

# 2. String -> float (decimal values ke liye)
price = float(input("Price likho: "))
print("GST ke baad:", price * 1.18)

# 3. Number -> str (text ke saath jodne ke liye)
marks = 92
msg = "Tumhare marks hain: " + str(marks)
print(msg)

# 4. Truthiness -> bool
print(bool(0), bool(1), bool(""), bool("hi"))  # False True False True78










