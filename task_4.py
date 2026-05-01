
def count_numbers(n):
    count = 0
    while n > 0:
        count += 1
        n = n // 10
    return count

def change_number(n):
    count = count_numbers(n)
    last = n % 10
    first = n // 10 ** (count - 1)
    middle = n % 10 ** (count - 1) // 10
    return last * 10 ** (count - 1) + middle * 10 + first

def main():
    first = int(input("Введите первое число: "))
    if count_numbers(first) < 3:
        print("Ошибка")
        return
    first = change_number(first)
    second = int(input("Введите второе число: "))
    if count_numbers(second) < 4:
        print("Ошибка")
        return
    second = change_number(second)
    print(first + second)

main()