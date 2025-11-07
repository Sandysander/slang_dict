my_dict ={"lol":'прикольно',
    "btw":'может быть',
    "idk":'не знаю',
    "кринж":'стыдно'
}

while True:
    user_input = input().lower()
    if user_input in my_dict:
        print(my_dict[user_input])
    else:
        q = input('Не хотите ли добавить новое слово? yes/no').lower()
        if q == 'yes':
            value = input('Добавьте перевод вашего сленга')
            my_dict[user_input] = value
            print("Успешно добавил")
    if input('Хотите выйти yes/no? ').lower() == "yes":
        break
