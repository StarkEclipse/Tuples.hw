# packing
mytuple = ("Onore", 16, 182, "Gaming", True, [23,45])

# unpacking
name, age, height, hobby, skill, phnumber = mytuple
print(mytuple)

print(name)
print(skill)

# index number
print(mytuple [1])
print(mytuple [5][1])
print(mytuple [1:5])
print(mytuple[:])

mytuple [5][1] = 9

print(mytuple)