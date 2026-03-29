kullanici_adi="osman"
sifre="8221"
hak=3
while hak>0:
    girilen_kullanici=input("kullanıcı adınızı giriniz:")
    if girilen_kullanici!=kullanici_adi:
        print("kullanıcı adı yanlış!")
        continue
    girilen_sifre=input("şifre gir:")
    if girilen_sifre==sifre:
        print("giriş başarılı :)")
        break
    else:
        hak-=1
        print("şifre yanlış! kalan hak:",hak)
        if hak==0:
            print("Birden fazla yanlış giriş yaptınız lütfen sonra yine deneyin:")