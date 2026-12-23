def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact = fact*i
    print(fact)

def main():
    value = int(input("Enter a Number:"))
    print("Factorial is:")

    factorial(value)


if __name__ == "__main__":
    main()