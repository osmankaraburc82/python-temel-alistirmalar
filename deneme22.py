isimler=[]
for i in range(3):
    isim=input("isim gir:")
    isimler.append(isim)
for idx,lang in enumerate(isimler,start=1):
    print(f"{idx},{isim}")