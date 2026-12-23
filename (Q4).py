def evenNumber(num):
    for i in range(2,num+1):
        if (i % 2 == 0):
            print(i)        

def main():
    value = int(input("Enter a Number: "))
    print("Even Numbers are:")

    evenNumber(value)
    
if __name__ == "__main__":
    main()