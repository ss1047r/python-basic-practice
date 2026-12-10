#Write a program to find the smallest digit in a number n.

n = int(input("Enter your number: "))

smallest = None

while n > 0:
    digit = n % 10
    if smallest is None or digit < smallest:
        smallest = digit
    n = n // 10

print(f"Smallest number: {smallest}")