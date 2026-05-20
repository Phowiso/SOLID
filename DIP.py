# Демонстрация принципа инверсии зависимостей

from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def get_data(self):
        pass

class MySQLDatabase(Database):
    def get_data(self):
        return "Данные из MySQL"

class Application:
    def __init__(self, db: Database):
        self.db = db  # внедрение зависимости через конструктор

    def display_data(self):
        data = self.db.get_data()
        print(data)

# Пример использования
mysql_db = MySQLDatabase()
app = Application(mysql_db)
app.display_data()