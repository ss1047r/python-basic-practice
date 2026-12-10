#Write a program to check whether a number n is a palindrome (reads the same reversed).

n = int(input("Enter your number: "))

enterd_number = n
reversed = 0

while n > 0:
    digit = n % 10
    reversed = reversed * 10 + digit
    n = n // 10

if enterd_number == reversed:
    print("Number is palindrome")
else:
    print("Number is not palindrome")