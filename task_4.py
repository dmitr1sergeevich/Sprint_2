class EmployeeSalary:
    hourly_payment = 400 

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours is None and rest_days is not None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        cls.hourly_payment = new_payment

    def salary(self):
        return self.hours * self.hourly_payment

employee = EmployeeSalary.get_hours(name="Dmitriy", hours=None, rest_days=2, email=None)

employee = EmployeeSalary.get_email(name=employee.name, hours=employee.hours, rest_days=employee.rest_days, email=employee.email)

print(f"Имя: {employee.name}")
print(f"Часы работы: {employee.hours}")
print(f"Email: {employee.email}")
print(f"Зарплата: {employee.salary()} руб.")

EmployeeSalary.set_hourly_payment(500)
print(f"Зарплата после повышения ставки: {employee.salary()} руб.")