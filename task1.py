num = int(input("Введите число: "))
pros_ch = False
if num < 2:
    print("Это не простое число")
else:
    pros_ch = True
    for i in range(2, num):
            if num % i == 0:
                pros_ch = False
                break

    if pros_ch:
        print("Это простое число")
    else:
        print("Это не простое число")