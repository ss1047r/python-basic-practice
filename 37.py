# Write a program to reverse a number n.

user_input = int(input("Enter the number: "))
reversed = 0

while user_input > 0:
    digit = user_input % 10
    reversed = reversed * 10 + digit
    user_input = user_input // 10

print("Reversed number: ", reversed)
