try:
    sayi=float(input("bir sayı giriniz:"))
    if sayi >0 and sayi <= 50:
        print("düşük")
    elif sayi >50 and sayi <= 80:
        print("orta")
    elif sayi >80 and sayi <= 100:
        print("yüksek")
    else:
        print("geçersiz değer")
except:
    print("lütfen sayı giriniz")
