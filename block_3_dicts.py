# 13. Оновлення інвентарю
inventory = {"apple": 5, "banana": 10, "orange": 8}
inventory["banana"] += 3
print(f"Оновлений банани: {inventory['banana']}")

# 14. Підрахунок символів
def count_symbols(text):
    result = {}
    for char in text:
        result[char] = result.get(char, 0) + 1
    return result

print(f"Частота 'hello': {count_symbols('hello')}")

# 15. Фільтрація значень
print("Ключі зі значенням > 5:")
for key, value in inventory.items():
    if value > 5:
        print(f"- {key}")

# 16. Dict Comprehension
squares = {x: x**2 for x in range(1, 6)}
print(f"Квадрати: {squares}")

# 17. Об'єднання словників
d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
# Modern way (Python 3.9+)
merged = d1 | d2
print(f"Об'єднаний словник: {merged}")

# 18. Безпечний пошук
def safe_get(d, key):
    return d.get(key, "Не знайдено")

data = {"id": 1, "name": "Admin"}
print(f"Пошук 'role': {safe_get(data, 'role')}")
print(f"Пошук 'name': {safe_get(data, 'name')}")