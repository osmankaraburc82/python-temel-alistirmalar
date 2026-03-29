try:
    yil=int(input("bir yıl giriniz:"))
    if yil % 4 ==0 and yil % 100 !=0 and yil % 400 ==0:
        print("artık yıl")
    else:
        print("artık yıl değil")
except:
    print("lütfen sayı giriniz")