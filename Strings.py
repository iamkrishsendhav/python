name = "Krish, Sendhav"

#slicing
print(name[6:])
print(name[:6])
print(name[6:8])
print(name[0])

#modify

print(name.upper())
print(name.lower())

#Remove Whitespace
name2 = "    Kuldeep Malviya    "
print(name2.strip())

#Replace String

print(name.replace("K", "M"))

#Split String

print(name.split(","))

#String Concatenation

allName = name +name2
print(allName)

name = name + "na"
print(name)