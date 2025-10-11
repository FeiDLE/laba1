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