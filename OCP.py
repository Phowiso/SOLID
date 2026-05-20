# Демонстрация принципа открытости/закрытости

from abc import ABC, abstractmethod

class SalaryCalculator(ABC):
    @abstractmethod
    def calculate(self, employee):
        pass  # метод расчета зарплаты

class BonusSalaryCalculator(SalaryCalculator):
    def calculate(self, employee):
        # расчёт зарплаты с бонусами
        return employee.base_salary + employee.bonus

class Employee:
    def __init__(self, name, base_salary, bonus=0):
        self.name = name
        self.base_salary = base_salary
        self.bonus = bonus

# Пример использования
employee = Employee("Bob", 1000, 200)
calculator = BonusSalaryCalculator()
print(calculator.calculate(employee))