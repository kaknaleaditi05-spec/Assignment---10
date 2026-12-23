def oddNumber(num):
    for i in range(0,num+1):
        if (i % 2 != 0):
            print(i)        

def main():
    value = int(input("Enter a Number: "))
    print("Odd Numbers are:")

    oddNumber(value)
    
if __name__ == "__main__":
    main()