class A:
    varA=("Welcome to class A ")
    
class B:
    varB=("Welcome to class B ")

class C(A,B):
    varC=("Welcome to class C ")
    
a1=C()
print(a1.varA)
print(a1.varB)
print(a1.varC)
