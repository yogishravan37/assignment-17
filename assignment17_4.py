x = int(input("enter a number : "))
sum = 0



for i in range(1,x):
    if x % i == 0:
        sum = sum + i
    print(sum)
    
