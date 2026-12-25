print(' *** Water Supply Calculator ***')
unit = int(input('Total usage : '))

if unit <= 10:
    rate = unit * 5
elif unit <= 50:
    rate = 50 + (unit - 10) * 10
elif unit <= 100:
    rate = 450 + (unit - 50) * 12
elif unit <= 500:
    rate = 1050 + (unit - 100) * 15
elif unit <= 1000:
    rate = 7050 + (unit - 500) * 18
elif unit <= 5000:
    rate = 16050 + (unit - 1000) * 20
else:
    rate = 96050 + (unit - 5000) * 21

print(f'Total Amount = {rate:,.2f} baht')
print('===== End of program =====')
