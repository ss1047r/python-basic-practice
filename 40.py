#Write a program to count the number of even digits and odd digits in a number n.

n = int(input("Enter your number: "))

even_count = 0
odd_count = 0

while n > 0:
    digit = n % 10
    if n % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
    n = n // 10

print(f"Even number count is {even_count} and odd number count is {odd_count}")