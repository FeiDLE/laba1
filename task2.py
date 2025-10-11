spisok = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
summ = 0
for i in spisok:
     if i % 3 == 0:
         summ += i
         print("Сумма чисел, кратных 3: ", summ)