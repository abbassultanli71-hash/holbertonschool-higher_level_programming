#!/usr/bin/python3
for num in range(0, 100):
    first_digit = num // 10
    second_digit = num % 10
    if first_digit >= second_digit:
        continue
    print("{:02d}".format(num), end=", ")
