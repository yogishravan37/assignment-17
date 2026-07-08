def main():
    a = int(input("enter a number :"))
    b = fact(a)
    print(b)
def fact(a):
    sum = 1
    for i in range (1,a+1):
        sum = sum * i
    return sum

if __name__ == "__main__":
    main()