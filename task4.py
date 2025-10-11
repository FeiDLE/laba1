number = input("Введите число: ")

summ = 0
for digit in number:
    summ += int(digit)

print("Сумма всех цифр числа:", summ)