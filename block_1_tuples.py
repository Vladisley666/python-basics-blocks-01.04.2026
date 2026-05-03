def get_user():
    """Повертає ім'я, вік та місто проживання користувача."""
    return ("Олексій", 25, "Київ")

# 1. Розпакування
name, age, city = get_user()
print(f"Користувач: {name}, Вік: {age}, Місто: {city}")

# 2. Розпакування в циклі
points = [(1, 2), (3, 4), (5, 6)]
for x, y in points:
    print(f"X: {x}, Y: {y}")

# 3. Оператор * для залишку
numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
def get_elements(t):
    first, second, *rest = t
    return first, second, rest

f, s, other = get_elements(numbers)
print(f"Перший: {f}, Другий: {s}, Інші: {other}")

# 4. Swap (Обмін значеннями)
a, b = 5, 10
a, b = b, a
print(f"a: {a}, b: {b}")

# 5. Сума та середнє арифметичне
def calculate_stats(data_list):
    total = sum(data_list)
    average = total / len(data_list) if data_list else 0
    return total, average

print(f"Статистика [1, 2, 3, 4, 5]: {calculate_stats([1, 2, 3, 4, 5])}")

# 6. Перевірка незмінності (Immutable)
cities = ("Київ", "Львів", "Одеса", "Харків", "Дніпро")
try:
    cities[0] = "Вінниця"
except TypeError as e:
    print(f"Очікувана помилка: {e}")