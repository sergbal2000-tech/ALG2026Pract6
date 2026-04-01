def f(n):
    try:
        return 100/n
    except TypeError:
        return "Вы ввели не число"
    except ZeroDivisionError:
        return "Нельзя делить на ноль"

try:
    numb = input("Введите число: ")
    a = numb
    numb = float(numb)
except ValueError:
        print("Вы ввели не число")
print(f"100/{a}: {f(numb)}")
    
