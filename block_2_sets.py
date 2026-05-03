math_club = {"Ivan", "Olga", "Petro"}
science_club = {"Olga", "Maria", "Ivan"}

# 7. Логічні операції
both = math_club.intersection(science_club)
only_math = math_club.difference(science_club)
all_students = math_club.union(science_club)

print(f"Обидва: {both}")
print(f"Тільки математика: {only_math}")
print(f"Усі: {all_students}")

# 8. Функція унікальності
def is_unique(data):
    return len(data) == len(set(data))

print(f"Чи унікальний [1, 2, 3]? {is_unique([1, 2, 3])}")
print(f"Чи унікальний [1, 2, 2]? {is_unique([1, 2, 2])}")

# 9. Видалення дублікатів в один рядок
data = [1, 2, 2, 3, 4, 4, 4, 5]
unique_data = list(set(data))
print(f"Без дублікатів: {unique_data}")

# 10. Перевірка наявності (O(1))
random_numbers = {1, 4, 10, 22, 5}
print(f"Чи є 10 у множині? {10 in random_numbers}")

# 11. Підмножина
set_a = {1, 2}
set_b = {1, 2, 3, 4}
print(f"Чи є {set_a} підмножиною {set_b}? {set_a.issubset(set_b)}")

# 12. Безпечне видалення (discard)
my_set = {1, 2, 3}
my_set.discard(10) # Не викликає помилку
my_set.discard(2)
print(f"Множина після discard: {my_set}")