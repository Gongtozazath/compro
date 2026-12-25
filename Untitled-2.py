print(' *** Min Max Avg ***')
str = input("Enter 3 numbers : ")
a,b,c = str.split()
a = float(a)
b = float(b)
c = float(c)

if a > b:
    a, b = b, a
if b > c:
    b, c = c, b
if a > b:
    a, b = b, a

min_val = a
mid_val = b
max_val = c

print(f'min, mid, max ==> {min_val:.2f}, {mid_val:.2f}, {max_val:.2f}')
print(f'Average ==> {(min_val+mid_val+max_val)/3:.2f}')