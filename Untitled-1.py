print(' *** Integer Property ***')
num = input('Enter a whole number : ')
num = int(num)

if num > 0:
    num_type = 'positive integer'
elif num < 0:
    num_type = 'negative integer'
else :
    num_type = 'zero integer'

if num < 0:
    magnitude = -num
else:
    magnitude = num

if num % 2 == 0:
    parity = 'Even'
else:
    parity = 'Odd'

print(f"    type => {num_type}")
print(f"    Magnitude => {magnitude}")
print(f"    Parity => {parity}")
print('===== End of program =====')