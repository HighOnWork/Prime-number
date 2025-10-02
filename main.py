def is_prime(num):
    count = 0
    divider = num
    for i in range(num):
        if num % divider == 0:
            count += 1
        divider -= 1
    if count == 2:
        print('Prime')
    else:
        print("Composite")


def main():
    print("Prime number selector")
    num = int(input("Enter the number you want to check if it is prime or not: "))
    is_prime(num)

if __name__ == "__main__":
    main()



    