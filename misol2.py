amallar = {"+": lambda a,b: a+b,"-":lambda a,b: a-b,"*":lambda a,b:a*b,"/": lambda a,b:a/b,"**":lambda a,b: a**b}

son1 = float(input("Birinchi sonni kiriting: "))
amal = input("Qaysi amalni bajarasiz: (+,-,*,/,**): ")
son2 = float(input("Ikkinchi sonni kriting: "))

if amal not in amallar: 
    print("Bunday amal mavjud emas!")

elif amal == "/" and son2 ==0:
    print("0 ga bolib bolmaydi!")

else:
    natija = amallar[amal](son1,son2)
    print("Natija: ",natija)