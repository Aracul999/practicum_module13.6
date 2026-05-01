def pendulum():
    start = float(input("Введите начальную амплитуду: "))
    stop = float(input("Введите амплитуду остановки: "))
    count = 0
    while start > stop:
        start = start * 0.916
        count += 1
    print("Маятник остановился через", count, "колебаний")

pendulum()