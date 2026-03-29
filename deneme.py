try:
    sayi=int(input("bir sayı giriniz:"))
    if sayi < 0:
        print("Negatif sayı")
    elif sayi==0:
        print("sıfır")
    elif sayi >0:
        print("pozitif sayı")
except:
     print("geçersiz değer girdiniz")
    