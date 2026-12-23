#print first N natural numbers:

def sum_Naturalnumbers(num):
    sum = 0
    for i in range(1,num+1):
        sum = sum+i
    print (sum)

def main():
    value = int(input("Enter a Number:"))
    print("Addition of Natural Numbers is:")

    sum_Naturalnumbers(value)

if __name__ == "__main__":
    main()