# Задание 1
print("Добро пожаловать!")

# Задание 2
name = input("Введите ваше имя: ")
print("Привет, " + name + "!")

# Задание 3
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
print("Сумма:", num1 + num2)

# Задание 4
a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
print("Сложение:", a + b)
print("Вычитание:", a - b)
print("Умножение:", a * b)
print("Деление:", a / b)
print("Целочисленное деление:", a // b)
print("Остаток от деления:", a % b)
print("Возведение в степень:", a ** b)

# Задание 5
num = int(input("Введите число: "))
if num % 2 == 0:
    print("Чётное")
else:
    print("Нечётное")

# Задание 6
num = float(input("Введите число: "))
if num > 0:
    print("Положительное")
elif num < 0:
    print("Отрицательное")
else:
    print("Ноль")

# Задание 7
n = int(input("Введите число: "))
for i in range(1, 11):
    print(n, "×", i, "=", n * i)

# Задание 8
n = int(input("Введите число: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Факториал:", fact)

# Задание 9
n = int(input("Введите число: "))
is_prime = True
if n <= 1:
    is_prime = False
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
if is_prime:
    print("Простое")
else:
    print("Составное")

# Задание 10
a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))
c = float(input("Введите третье число: "))
print("Минимум:", min(a, b, c))
print("Максимум:", max(a, b, c))