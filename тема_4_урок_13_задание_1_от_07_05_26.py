import random

# 1. Задаю размерность матриц
rows = 10
cols = 10

# 2. Создаю первую матрицу и заполняю её случайными числами
matrix_1 = []
for i in range(rows):
    row = []
    for j in range(cols):
        # Генерирую случайное число от -100 до 100
        number = random.randint(-100, 100)
        row.append(number)
    matrix_1.append(row)

# 3. Создаю вторую матрицу аналогичным образом
matrix_2 = []
for i in range(rows):
    row = []
    for j in range(cols):
        number = random.randint(-100, 100)
        row.append(number)
    matrix_2.append(row)

# 4. Складываю матрицы в третью матрицу (matrix_3)
matrix_3 = []
for i in range(rows):
    row_sum = []
    for j in range(cols):
        # Складываю элементы, стоящие на одинаковых позициях
        element_sum = matrix_1[i][j] + matrix_2[i][j]
        row_sum.append(element_sum)
    matrix_3.append(row_sum)

# Вывод результата (для проверки)
print("Матрица 1:")
for row in matrix_1:
    print(row)

print("\nМатрица 2:")
for row in matrix_2:
    print(row)

print("\nРезультат сложения (Матрица 3):")
for row in matrix_3:
    print(row)

# GitHub: https://github.com/lanaabozina/Topic_4_lesson_13.git