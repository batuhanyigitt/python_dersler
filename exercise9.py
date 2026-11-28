from datetime import datetime

now = datetime.now()
year = now.strftime("%Y")
month = now.strftime("%m")

byear = int(input("dogum yilinizi giriniz: "))
bmonth = int(input("dogum ayinizi giriniz: "))
bname = str(input("adinizi giriniz: "))
year = int(year)
month = int(month)

if(byear < year):
    if(bmonth < month): 
        x = year - byear 
        y = month - bmonth
        z = bname
        print(f"ismin {z} ve yasin {x} ve su {y} kadar ayliksin")
    else: 
        x = (year - byear) - 1
        y = (12 - month) + month
        z = bname
        print(f"ismin {z} ve yasin {x} ve de su {y} kadar ayliksin")
else:
    print("yanlis bilgi girdiniz.")