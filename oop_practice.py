class Student:
    def __init__(self, full_name, group):
        self.full_name = full_name
        self.group = group
        self.grades = []

    def add_grade(self, grade):
        if type(grade) is not int or grade < 2 or grade > 5:
            raise ValueError("Оценка от 2 до 5")
        self.grades.append(grade)

    def average(self):
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def is_excellent(self):
        if not self.grades:
            return False
        return self.average() >= 4.5 and min(self.grades) >= 4


class Rectangle:
    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("Нужны положительные числа")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return (self.width + self.height) * 2

    def scale(self, factor):
        if factor <= 0:
            raise ValueError("Нужно положительное число")
        self.width *= factor
        self.height *= factor


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty=1):
        if price <= 0 or qty <= 0:
            raise ValueError("Цена и количество > 0")
        for item in self.items:
            if item["name"] == name:
                item["qty"] += qty
                return
        self.items.append({"name": name, "price": price, "qty": qty})

    def remove_item(self, name, qty=1):
        for item in self.items:
            if item["name"] == name:
                item["qty"] -= qty
                if item["qty"] <= 0:
                    self.items.remove(item)
                return
        raise KeyError("Товар не найден")

    def total_price(self):
        return sum(item["price"] * item["qty"] for item in self.items)

    def __str__(self):
        if not self.items:
            return "Пусто"
        res = ""
        for item in self.items:
            res += f"{item['name']}: {item['price']} x {item['qty']}\n"
        return res.strip()


class CalendarEvent:
    def __init__(self, title, duration_minutes):
        if type(duration_minutes) is not int or duration_minutes <= 0:
            raise ValueError("Минуты > 0")
        self.title = title
        self.duration_minutes = duration_minutes

    def extend(self, minutes):
        self.duration_minutes += minutes

    @classmethod
    def from_hours(cls, title, hours):
        return cls(title, int(hours * 60))

    @staticmethod
    def is_long(duration_minutes):
        return duration_minutes > 120


if __name__ == "__main__":
    s1 = Student("Иванов", "ИС-21")
    s1.add_grade(5)
    s1.add_grade(5)
    s2 = Student("Петров", "ИС-21")
    s2.add_grade(4)
    print(s1.average(), s1.is_excellent())
    print(s2.average(), s2.is_excellent())

    r = Rectangle(3, 4)
    print(r.area(), r.perimeter())
    r.scale(2)
    print(r.area())

    cart = ShoppingCart()
    cart.add_item("Хлеб", 50, 2)
    cart.add_item("Молоко", 90)
    cart.add_item("Сыр", 300)
    cart.remove_item("Хлеб", 1)
    print(cart)
    print(cart.total_price())

    ev = CalendarEvent.from_hours("Урок", 1.5)
    print(CalendarEvent.is_long(ev.duration_minutes))
    ev.extend(40)
    print(CalendarEvent.is_long(ev.duration_minutes))

