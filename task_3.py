def reverse_number(n):
    new = 0
    while n > 0:
        digit = n % 10
        new = new * 10 + digit
        n = n // 10
    return new

n = int(input("Введите первое число: "))
k = int(input("Введите второе число: "))

print("Первое число наоборот:", reverse_number(n))
print("Второе число наоборот:", reverse_number(k))
