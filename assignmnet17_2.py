def star(n):
    for i in range(n):
        for j in range(n):
            print("*",end=" ")
        print()


def main():
    a = int(input("enter a number :"))
    b = star(a)
    print(b)

if __name__ == "__main__":
    main()








