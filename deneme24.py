isimler=[]
while True:
    isim=input("isim gir(çıkmak için q):")
    if isim =="q":
        break

    isimler.append(isim)

    for i,isim in enumerate(isimler,start=1):
     print(f"{i}.{isim}")