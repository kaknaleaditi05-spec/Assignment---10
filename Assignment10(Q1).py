#Multiplication table:

def mul_Table(num):
     for i in range (1,11,1):
        print( num * i) 
            
def main():
    value = int(input("Enter a Number:"))
    print("Table is :")

    Ans = mul_Table(value)

if __name__ == "__main__":
    main()