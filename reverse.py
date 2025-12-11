n = int(input('Enter a number :'))
reverse_num = 0

# repeat until number becomes zero
while n > 0:
    last_digit = n % 10            # take last digit
    reverse_num = reverse_num * 10 + last_digit   # add it to reversed number
    n = n // 10                     # remove last digit

print("Reversed:", reverse_num)
