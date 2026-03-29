try:
    sayi=float(input("bir sayı giriniz:"))
    kalan1 =  sayi % 5
    kalan2 = sayi % 2
    if kalan1 == 0 and kalan2 == 0:
        print("2 ve 5 e tam bölünüyor")
    elif kalan1 == 0 and kalan2 != 0:
        print("sadece 5 e tam bölünüyor")
    elif kalan1 !=0 and kalan2 ==0:
        print("sadece 2 ye tam bölünüyor")
    else:
        print("hiçbirine bölünmüyor")
except:
    print("lütfen bir sayı giriniz")