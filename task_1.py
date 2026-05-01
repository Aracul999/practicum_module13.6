a = float(input("Введите число: "))
count = 0
while a > 10:
    a = a / 10
    count += 1
while a < 1:
    a = a * 10
    count -= 1
print(a ,'* 10 **' , count)

