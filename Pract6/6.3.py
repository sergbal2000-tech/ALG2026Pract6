def f(x):
    try:
        d,m,y = map(int, x.split('.'))
        if d * m == y % 100:
            return True
        else:
            return False
    except ValueError:
        return False

s = input("Введите дату с разделением через точку: ")
if f(s):
    print(f"{s} магическая дата")
else:
    print(f"{s} не магическая дата")
