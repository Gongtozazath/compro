print(' *** Data type integer float string ***')
word = input("Enter a word : ")

try:
    num = int(word)
    print(f'{num} * 2 = {num * 2}')
except ValueError:
    try:
        num = float(word)
        print(f"{num:.3f} / 3 = {num/3:.3f}")
    except ValueError:
        print(f'{word} {word} {word}')

print('===== End of program =====')