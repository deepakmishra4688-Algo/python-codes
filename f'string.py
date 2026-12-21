a = 55
b = 55

print(f"avg of {a} & {b} is {(a+b)/2}")


price = 677
qty = 6
print(f"Total : {price * qty}")


name = input("Name: ")
print(f"Hello {name.strip().title()}")


price = float(input("Price: "))
gst = 0.99
print(f"Final : {price*(1+gst): .2f}")


user = input("User: ")
role = input("Role: ")
active = input("Active (y/n): ").lower() == "y"
print(f"""User : {user}
Role: {role}
Active: {active}""")
