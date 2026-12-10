#Write a program to replace all zeros in a number n with the digit 5


n = int(input("Enter your number: "))

if n == 0:
    print(5)
else:
    new_num = 0

    while n > 0:
        digit = n % 10

        if digit == 0:
            digit = 5

        new_num = new_num * 10 + digit
        n = n // 10

    result = 0

    while new_num > 0:
        digit = new_num % 10
        result = result * 10 + digit
        new_num = new_num // 10

    print(result)
