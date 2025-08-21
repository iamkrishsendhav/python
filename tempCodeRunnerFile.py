num=10
res = num.__add__(5) 
print(res) #15

num=12
val = int.__str__(num)
print(type(val)) #string

square = lambda x : x * x

n = square(5)  #calling lambda function

print(n)