# 19. Сортування за довжиною
names = ["Anna", "Oleksandr", "Ivan", "Danylo"]
names.sort(key=len)
print(f"Відсортовані імена: {names}")

# 20. Кожен другий елемент
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Кожен другий: {nums[::2]}")

# 21. Реверс списку
print(f"Зворотний порядок: {nums[::-1]}")

# 22. Фільтрація парних
def get_evens(items):
    return [x for x in items if x % 2 == 0]

print(f"Парні з {nums}: {get_evens(nums)}")

# 23. Створення словника через zip
keys = ["id", "name"]
values = [1, "Admin"]
config = dict(zip(keys, values))
print(f"Словник із zip: {config}")

# 24. Матриця 3x3
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
center = matrix[1][1]
print(f"Матриця:")
for row in matrix: print(row)
print(f"Центральний елемент: {center}")