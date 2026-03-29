try:
    sayi1=float(input("birinci sayıyı giriniz"))
    sayi2=float(input("ikinci sayıyı giriniz"))
    sayi3=float(input("üçüncü sayıyı giriniz"))
    if sayi1 > sayi2 >sayi3:
        print(f"sayi{sayi1:.2f}")
    if sayi1 > sayi3 > sayi2:
        print(f"sayi{sayi1:.2f}")
    if sayi1>sayi2==sayi3:
        print(f"sayi{sayi1:.2f}")
    if sayi2 > sayi1 >sayi3:
        print(f"sayi{sayi2:.2f}")
    if sayi2 > sayi3 > sayi1:
        print("sayi2")
    if sayi2>sayi1==sayi3:
        print("sayi2")
    if sayi3 > sayi2 >sayi1:
        print("sayi3")
    if sayi3 > sayi1 > sayi2:
        print("sayi3")
    if sayi3>sayi2==sayi1:
        print("sayi3")
except:
    print("geçersiz değer girdiniz")
    