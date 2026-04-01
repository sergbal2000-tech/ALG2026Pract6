def f(n):
    return n%3 == 0

numb = int(input("Введите число: "))
if f(numb):
    print(f"{numb} делится на 3")
else:
    print(f"{numb} не делится на 3")
