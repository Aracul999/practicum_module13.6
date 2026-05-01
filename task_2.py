def maximum_of_two(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

def maximum_of_three(num1, num2, num3):
    temp = maximum_of_two(num1, num2)
    return maximum_of_two(temp, num3)

print(maximum_of_three(5, 6, 7))
print(maximum_of_three(9, 2, 6))



