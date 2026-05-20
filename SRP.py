# Демонстрация принципа единственной ответственности

class User:
    def __init__(self, name, email):
        self.name = name  # имя пользователя
        self.email = email  # email пользователя

class EmailService:
    def send_email(self, user, message):
        # Отправка письма пользователю
        print(f"Отправка письма {user.email}: {message}")

# Пример использования
user = User("Alice", "alice@example.com")
email_service = EmailService()
email_service.send_email(user, "Добро пожаловать!")