a = int(input("1. kenar: "))
b = int(input("2. kenar: "))
c = int(input("3. kenar: "))

if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("Eşkenar üçgen")
    elif a == b or a == c or b == c:
        print("İkizkenar üçgen")
    else:
        print("Çeşitkenar üçgen")
else:
    print("Geçersiz üçgen")