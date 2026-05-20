# Демонстрация принципа подстановки Лисков

class Bird:
    def fly(self):
        print("Я лечу!")

class Sparrow(Bird):
    pass  # воробей летает, поведение соответствует базовому классу

class Ostrich(Bird):
    def fly(self):
        # Страусы не умеют летать, нарушая LSP
        raise Exception("Страусы не умеют летать!")

# Правильное решение
class FlyingBird(Bird):
    def fly(self):
        print("Я лечу!")

class NonFlyingBird(Bird):
    def walk(self):
        print("Я иду!")