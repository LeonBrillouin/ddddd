







hak = 10
cevap = 'MERRABO'
while hak > 0 :

    a=input("harf mi yoksa tahmin mi girmek istiyorsun? H/T ")
    if a == "H" :
        y=input('Harfi gir ')
        b=y.upper()

        if b in cevap :
            for x in range(len(cevap)) :
                if b == cevap[x] : print(f'{b} harfi {x+1} konumunda bulunuyor')
        elif b not in cevap :
            print('Yazdığın harf cevapta yok')
            hak =hak- 1
            print(f'Kalan hak: {hak}')
    elif a == "T":
        h = input('Tahmini gir: ').upper()

        if h == cevap:
            print('Tebrikler kazandın!')
            break
        else:
            print('Yanlış tahmin, kaybettin')
            break

    else:
        print("Geçersiz seçim")

if hak == 0:
        print("Hakkın bitti, oyun over!")


