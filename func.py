import math
def standart_sapma(*args) :
    n = len(args)
    if n < 2 :
        return 0
    else :
        global ort
        ort = sum(args) / n
        toplam = sum((x - ort)**2 for x in (args))
        return math.sqrt(toplam / (n - 1.0))






