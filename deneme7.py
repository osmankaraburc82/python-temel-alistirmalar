try:
    not1=float(input("birinci notunuzu giriniz:"))
    not2=float(input("ikinci notunuzu giriniz:"))
    not3=float(input("üçüncü notunuzu giriniz:"))
    ortalama=(not1+not2+not3)//3
    if ortalama >=85 and ortalama <=100:
        print("takdir")
    elif ortalama < 0 and ortalama >100:
        print("geçersiz not girdiniz")
    elif ortalama >= 70 and ortalama <= 84:
        print("teşekkür")
    elif ortalama >= 50 and ortalama <= 69:
        print("geçti")
    elif ortalama < 50 and ortalama >= 0:
        print("kaldı")
    elif ortalama < 0 and ortalama >100:
        print("geçersiz not girdiniz")
except:
    print("lütfen sayı giriniz")