a = tuple(map(int,input("Введите значение:")))

first_sum = sum(a[:3])
second_sum = sum(a[3:6])

if first_sum == second_sum:
    print("Счастливый билет")
else: 
    print("Несчастливый билет")
