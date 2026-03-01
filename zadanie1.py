n = int(input("Введите число n: "))

total_sum = 0
even_count = 0

for i in range(1, n + 1):
    total_sum += i

    if i % 2 == 0:
        even_count += 1

print(f"Сумма чисел от 1 до {n}: {total_sum}")
print(f"Количество четных чисел от 1 до {n}: {even_count}")