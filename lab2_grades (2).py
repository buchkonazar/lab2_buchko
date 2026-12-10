# Лабораторна робота 2: перегляд оцінок після авторизації

# Імітована "база даних": логін -> пароль та список оцінок
users = {
    "ivan":   {"password": "6666", "grades": [12, 10, 7, 4, 9, 11, 3]},
    "olena":  {"password": "2222", "grades": [8, 9, 10, 12, 11, 7]},
    "petro":  {"password": "3333", "grades": [2, 4, 5, 3, 6, 1, 8]},
    "maria":  {"password": "4444", "grades": [5, 6, 7, 8, 12, 4, 10, 9]},
    "andrii": {"password": "5555", "grades": [1, 2, 3, 4, 5, 6]},
    "nazar":  {"password": "1111", "grades": [9, 11, 6, 3, 12, 8, 2, 10]},
}


def login():
    """Запитує логін і пароль, повертає логін або None."""
    username = input("Логін: ").strip()
    password = input("Пароль: ").strip()

    user = users.get(username)
    if user is not None and user["password"] == password:
        return username
    return None


def show_grades(username):
    grades = users[username]["grades"]

    satisfactory = 0    # оцінки 5-12
    unsatisfactory = 0  # оцінки 1-4

    for g in grades:
        if 5 <= g <= 12:
            satisfactory += 1
        elif 1 <= g <= 4:
            unsatisfactory += 1

    print(f"\nВітаємо, {username}!")
    print("Ваші оцінки:", ", ".join(map(str, grades)))
    print(f"Задовільних (5-12): {satisfactory}")
    print(f"Незадовільних (1-4): {unsatisfactory}")


def main():
    attempts = 3
    while attempts > 0:
        username = login()
        if username:
            show_grades(username)
            return
        attempts -= 1
        print(f"Невірний логін або пароль. Залишилось спроб: {attempts}\n")
    print("Доступ заборонено.")


if __name__ == "__main__":
    main()
