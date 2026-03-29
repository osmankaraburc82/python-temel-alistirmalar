try:
    cekilecek_tutar=float(input("çekmek istediğiniz para miktarını giriniz:"))
    bakiye=1000
    if cekilecek_tutar > 1000:
        print("1000 Tl bakiyeniz var")
    elif cekilecek_tutar <= 0:
        print("geçeriz miktar")
    elif cekilecek_tutar %50!=0:
        print("atm sadece 50 tl katını verir")
    else:
        print(f"paranız veriliyor{cekilecek_tutar:.2f}")
except:
    print("geçersiz değer girdiniz")