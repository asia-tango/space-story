import time


# Питання 1: питає число і чекає, поки напишемо його
def ask_number(question):
    while True:
        number = input(question).strip()
        print()
        if number.isdecimal():
            return int(number)
        print('🙂 Вжух! Ой, спробуй ще раз, будь ласка!')


# Питання 2: вибір лише 1 або 2
def ask_choice(question):
    while True:
        choice = input(question).strip()
        print()
        if choice in ('1', '2'):
            return choice
        print('🙂 Вжух! Ой, спробуй ще раз, будь ласка!')


# Гра починається
play = '1'
while play == '1':

    # Старт
    print('🚀 Ура! Ти капітан маленької ракети 🚀! Летимо до планети 🪐!')
    time.sleep(1)

    # Прибулець загадує загадку і чекає правильної відповіді
    print('👽 Ой! З планети нам махає прибулець 👽!')
    time.sleep(1)
    answer = ask_number('👽 Скільки буде 2 + 3? ')
    while answer != 5:
        print('👽 Ой! Не те число, подумай ще трішки 🤔')
        time.sleep(1)
        answer = ask_number('👽 Скільки буде 2 + 3? ')
    print('🎉 Ура! Правильно, 5! Ти молодець ⭐')
    time.sleep(1)

    # Вибір: дружити чи тікати
    print()
    print('✨ Що робимо?')
    print('1 - дружити з прибульцем 🤝')
    print('2 - втікати 💨')
    choice = ask_choice('👉 Твій вибір (1 або 2): ')
    time.sleep(1)

    # Різні історії
    if choice == '1':
        print('🤝 Ура! Прибулець стрибає від радості і дарує тобі зоряну карту 🗺️.')
    elif choice == '2':
        print('☄️ Вжух! Ти втікаєш, а добра комета ☄️  підвозить тебе додому!')
    time.sleep(1)

    # Граємо ще раз?
    print()
    print('Зіграємо ще раз? 🔁 ')
    print('1 - так')
    print('2 - ні')
    play = ask_choice('👉 Твій вибір (1 або 2): ')
    time.sleep(1)

# Прощаємось
print('👋 Ура! Дякую за гру, капітане! До зустрічі 🌟')
