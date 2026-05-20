# Демонстрация принципа разделения интерфейсов

from abc import ABC, abstractmethod

class Workable(ABC):
    @abstractmethod
    def work(self):
        pass

class Feedable(ABC):
    @abstractmethod
    def eat(self):
        pass

class HumanWorker(Workable, Feedable):
    def work(self):
        print("Человек работает")

    def eat(self):
        print("Человек ест")