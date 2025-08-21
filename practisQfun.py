heroes =["Salman","Shahrukh","SannyDeol","Ajaydevgan","Rajnikant"]
artist=["Praksh","shyam","chotu","Mahaveer","anita","Asha","Naresh"]

def  print_len(list):
    print(len(list))

# print_len(heroes)
# print_len(artist)

def print_list(list):
    for item in list:
        print(item, end=" ")
        
# print_list(heroes)

def cal_fact(n):
    fact =1
    for i in range(1,n+1):
        fact *= i
    print(fact)
    
# cal_fact(6)

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD =",inr_val,"INR")
    
converter(2)    