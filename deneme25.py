isimler=[]
while True:
    isim=input("isim gir(çıkmak için q):")
    if isim == "q":
        break
    if isim in isimler:
        print("bu isim zaten var!")
    else:
        isimler.append(isim)
print(isimler) 