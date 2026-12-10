#Write a program to find the sum of the first and last digit of a number n.

n = int(input("Enter your number: "))

my_arr = []

while n > 0:
    digit = n % 10
    my_arr.insert(0, digit)
    n = n // 10

sum_of_first_last_digit = my_arr[0] + my_arr[-1]
print(sum_of_first_last_digit)
