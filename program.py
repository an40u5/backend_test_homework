class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def go_to_work(self):
        print(f'{self.name} вышел на работу')

    def raise_salary(self, amount):
        self.salary += amount
        print(f'{self.name} повышен. Новая зарплата: {self.salary}')


emp1 = Employee('Максим', 'Автор', 90000)
emp2 = Employee('Андрей', 'Разработчик', 100000)

emp1.raise_salary(20000) # Максим повышен. Новая зарплата: 110000
print(emp1.salary) # 110000