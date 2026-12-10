#Write a program to find the largest digit in a number n.

n = int(input("Enter the number: "))

largest = 0
while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n = n // 10

print(f"Largest digit in a number: {largest}")