print("=" * 40,"\nВвод данных:")

# Свет и движение.
light = int(input("Введите значение освещения: "))
movement = input("Введите значение движения: ")
if light < 40 and movement == "Yes":
    print("Включить свет")
else:
    print("Свет не нужен")
print("_" * 40)

# Ночной режим.
mode = int(input("Введите время дня: "))
if mode >= 22:
    print("Переход в ночной режим")
else:
    print("Ёще рано")
print("_" * 40)

# Климат контроль.
temp = int(input("Введите температуру: "))
if 18 <= temp <= 26:
    print("Климат порядке")
else:
    print("Нужно изменить климат")
print("=" * 40)