words = ["Я", "пёсик", "Молодой", "котик", "Босс", "пськ"]

print("Слова, которые начинаются с заглавной буквы:")
for word in words:
    if word[0].isupper():
        print(word, end = " ")