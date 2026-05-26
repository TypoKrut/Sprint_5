import random
import string


def generate_random_string(length: int) -> str:
    # Генерирует случайную строку из латинских строчных букв и цифр заданной длины

    chars = string.ascii_lowercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def generate_login() -> str:
    # Генерирует случайный логин в формате email (логин@домен)
    
    username = generate_random_string(10)
    return f"{username}@test.ru"


def generate_password(length: int = 8) -> str:
    # Генерирует случайный пароль заданной длины
    
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))


def generate_name() -> str:
    # Генерирует случайное имя пользователя
    
    return "User_" + generate_random_string(6)
