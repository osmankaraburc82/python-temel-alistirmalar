cift=0
tek=0
while True:
    veri=input("bir sayı gir(çıkmak için q)")
    if veri =="q":
        break
    sayi=int(veri)
    if sayi%2==0:
        cift+=1
    else:
        tek+=1
print("çift",cift)
print("tek",tek)