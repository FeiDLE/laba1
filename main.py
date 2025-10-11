#Вариант 6, Войтенков Иван
#1)
# num = int(input("Введите число: "))
# pros_ch = False
# if num < 2:
#     print("Это не простое число")
# else:
#     pros_ch = True
#     for i in range(2, num):
#             if num % i == 0:
#                 pros_ch = False
#                 break
#
#     if pros_ch:
#         print("Это простое число")
#     else:
#         print("Это не простое число")
# #
# #     #2)
#      spisok = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
#  summ = 0
#  for i in spisok:
#      if i % 3 == 0:
#          summ += i
#          print("Сумма чисел, кратных 3: ", summ)
#
#          #3)
students = {
    "Анна": 20,
    "Иван": 22,
    "Кирилл": 19,
    "Алексей": 23,
    "Ольга": 18,
    "Екатерина": 20,
    "Матвей": 22
}

old = ""
max_age = 0

for name in students:
    age = students.get(name)
    if age > max_age:
        max_age = age
        old = name

print("\nСамый старший студент: ", old, "возраст: ",max_age)
#
#    #4)
# number = input("Введите число: ")
#
# summ = 0
# for digit in number:
#     summ += int(digit)
#
# print("Сумма всех цифр числа:", summ)
#
# #5)
# words = ["Я", "пёсик", "Молодой", "котик", "Босс", "пськ"]
#
# print("Слова, которые начинаются с заглавной буквы:")
# for word in words:
#     if word[0].isupper():
#         print(word, end = " ")
#
#         #6)
# words = ["пиво", "танки", "расслабон", "бабаха", "вазелиновое дрисло", "шершавчик"]
#
# word = input("Введите слово для поиска: ")
#
# if word in words:
#     print(f"Слово '{word}' есть в списке")
# else:
#     print(f"Слова '{word}' нет в списке.")
#
# #7)
# nums = (1, 5, 3, 8, 5, 9, 4, 2, 7, 0, 6)
# ind = nums.index(max(nums))
#
# print("Индекс максимального элемента: ", ind)
#
# #8)
# nums = [4, 3, 8, 1, 0, 2, 9, 7, 5, 6]
# nums.sort(reverse = True)
# print(nums)
#
# #9)
# s = input("Введите любую строку: ")
# print(len(set(s)))
#
# 10)
# a = {1, 2, 3}
# b = {1, 2, 3, 4}
#
# print(a <= b)
# print(b <= a)