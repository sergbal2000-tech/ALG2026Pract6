def f(ticn):
    tics = str(ticn)
    
    if ((len(str(ticn))) % 2) != 0:
        return False
    
    pol1 = sum(int(digit) for digit in tics[:(len(str(ticn))//2)])
    pol2 = sum(int(digit) for digit in tics[(len(str(ticn))//2):])
    
    return pol1 == pol2

tic = input("Введите номер билета: ")
if f(tic):
    print("Билет счастливый")
else:
    print("Билет не счастливый")
