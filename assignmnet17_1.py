def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def main():
    x = int(input("enter the first number :"))
    y = int(input("enter the second number :"))
    a = add(x,y)
    b = sub(x,y)
    c = mul(x,y)
    d = div(x,y)
    print("choose a for addition")
    print("choose b for substraction")
    print("choose c for mulitiplication")
    print("choose d for division")
   
    e = input("choose the operation you want to perform : ")

    if e == "a":
        print("addition is :",a)
    elif e == "b":
        print("substraction is :",b)
    elif e == "c":
        print("multiplication is :",c)
    else:
        print("multiplication is :",d)

if __name__ == "__main__":
    main()