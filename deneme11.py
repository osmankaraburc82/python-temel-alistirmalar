try:
    x=float(input("birinci sayıyı giriniz:"))
    y=float(input("ikinci sayıyı giriniz:"))
    z=float(input("üçüncü sayıyı giriniz:"))
    if x>y>z:
        print(f"en büyük sayı:{x:.2f}")
        print(f"ortanca sayı:{y:.2f}")
        print(f"en küçük sayı:{z:.2f}")
    elif x>z>y:
        print(f"en büyük sayı:{x:.2f}")
        print(f"ortanca sayı:{z:.2f}")
        print(f"en küçük sayı:{y:.2f}")
    elif y>x>z:
        print(f"en büyük sayı:{y:.2f}")
        print(f"ortanca sayı:{x:.2f}")
        print(f"en küçük sayı:{z:.2f}")
    elif y>z>x:
        print(f"en büyük sayı:{y:.2f}")
        print(f"ortanca sayı:{z:.2f}")
        print(f"en küçük sayı:{x:.2f}")
    elif z>y>x:
        print(f"en büyük sayı:{z:.2f}")
        print(f"ortanca sayı:{y:.2f}")
        print(f"en küçük sayı:{x:.2f}")
    elif z>x>y:
        print(f"en büyük sayı:{z:.2f}")
        print(f"ortanca sayı:{x:.2f}")
        print(f"en küçük sayı:{y:.2f}")
    else:
        print("hepsi eşit")
except:
    print("lütfen sayı giriniz")