def not_getir(score):
    if score >= 90:
        return "AA - Pekiyi"
    elif score >= 80:
        return "BB - İyi"
    elif score >= 70:
        return "CC - Orta"
    elif score >= 60:
        return "DD - Geçer"
    else:
        return "FF - Kaldı"
    
def not_yorumla(score): 
    if score >= 90: 
        return "harika bir not"
    elif score >= 80: 
        return "cok iyi, ama biraz daha calisirsan mukemmel olur"
    elif score >= 70: 
        return "fena degil, ama gelistirebilirsin"
    elif score >= 60: 
        return "zor ama gectin, biraz daha gayret"
    else: 
        return "maalesef kaldin."

try:
    kullanici_not = int(input("Notunuzu giriniz (0-100): "))

    if kullanici_not < 0:
        print("Negatif not giremezsiniz!")
    elif kullanici_not > 100:
        print("100'den büyük sayı yazamazsınız!")
    else:
        harf_notu = not_getir(kullanici_not)
        yorum = not_yorumla(kullanici_not)
        
        print("sonuc")
        print("---------")
        print(f"sayisal notunuz: {kullanici_not}")
        print(f"harf notunuz: {harf_notu}")
        print(f"yorum: {yorum}")

except ValueError:
    print("Lütfen sadece sayı giriniz!")















firstlist = ["apple", "apricaot", "banana", "tomato"]
print(firstlist)




def not_getir(score):
    if score >= 90:
        return "pekiyi"
    elif score >= 80:
        return "iyi"
    elif score >= 70:
        return "orta"
    elif score >= 60:
        return "gecer"
    else:
        return "kaldi"

kullanici_not = int(input("notunuzu giriniz: "))

if kullanici_not > 100:
    print("100'den buyuk sayi yazamazsin")
    
else: 
    notlar = not_getir(kullanici_not)
    print(f"Notunuz:  {notlar}")
    
    
    
    
    
def not_getir(score):
    if score >= 90:
        return "pekiyi"
    elif score >= 80:
        return "iyi"
    elif score >= 70:
        return "orta"
    elif score >= 60:
        return "gecer"
    else: 
        return "kaldi"
    
kullanici_not = int(input("notunuzu giriniz: "))

if kullanici_not > 100: 
    print("abartma")
else: 
    notlar = not_getir(kullanici_not)
    print(f"Notunuz: {notlar}")
    
    
    
   
 
 
 
 
 
 
 
 
 
 
    
''''
ilkliste = ["elma", "armut", "muz", "karpuz", "kavun"]
print(ilkliste)
print(ilkliste[:2])
print(ilkliste[1])
print(ilkliste[0])


yeniliste = ["CS", "101", "Lol", "Valorant", "fifa"]
if "CS" in yeniliste:
    print("CS var")

'''

def not_getir(score):
    if score >= 90:
        return "Pekiyi"
    elif score >= 80:
        return "iyi"
    elif score >= 70:
        return "ortta"
    elif score >= 60:
        return "gecer"
    else: 
        return "kaldi"
    
user_score = int(input("notunuzu giriniz: "))

if user_score > 100:
    print("abartma, gecerli not gir (0 - 100)")
else:
    grade = not_getir(user_score)
    print(f"Notunuz: {grade}")   
    


cars = {
    "araba1" : {
        "marka" : "toyota", 
        "year" : 2000
    }, 
    "araba2" : {
        "marka" : "ford", 
        "year" : 2022
    }, 
    "araba3" : {
        "marka" : "bmw", 
        "year": 2004
    }, 
}

print(cars)


firstdict = {
    "marka" : "Ford",
    "model" : "Mustang",
    "year": 1964
}

print(firstdict)


cars = {
    "araba1" : {
        "marka" : "toyota",
        "year" : 2000
    },
    "araba2" : {
        "marka" : "ford", 
        "year" : 2002
    },
    "araba3" : {
        "marka" : "bmw",
        "year" : 2002
    },
}
print(cars)



yeniliste = ["CS", "101", "batak", "LoL", "Valorant", "Rust"]
if "batak" in yeniliste:
    print("evet, bu listede")



sehir = ["Istanbul", "Ankara", "Izmir", "Bursa", "Adana"]
newlist = []

for x in sehir:
    if "a" in x: 
        newlist.append(x)
print(newlist)

thisdict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year" : 1964
}

print(thisdict)


cars = {
    "araba1" : {
        "marka" : "toyota",
        "year" : 2000
    },
    "araba2" : {
        "marka": "ford",
        "year" : 2001
    },
    "araba3" : { 
        "marka" : "bmw",
        "year" : 2002
    },
}
print(cars)



def merhaba():
    global b 
    b = "harika"
merhaba()
print("Python" + b)

ilkliste = ["elma", "armut", "muz", "karpuz"]
print(ilkliste)
print(ilkliste[:2])
print(ilkliste[1])
print(ilkliste[0])
print(ilkliste[2])


ilkliste = ["elma", "armut", "muz", "karpuz"]
print(ilkliste[:2])
print(ilkliste[:3])
print(ilkliste[1])
print(ilkliste[2])






''''
ilkliste = ["elma", "armut", "muz", "karpuz", "kavun"]
print(ilkliste)
print(ilkliste[:2])
print(ilkliste[1])
print(ilkliste[0])


yeniliste = ["CS", "101", "Lol", "Valorant", "fifa"]
if "CS" in yeniliste:
    print("CS var")

'''








def not_getir(score):
    if score >= 90:
        return "Pekiyi"
    elif score >= 80:
        return "iyi"
    elif score >= 70:
        return "ortta"
    elif score >= 60:
        return "gecer"
    else: 
        return "kaldi"
    
user_score = int(input("notunuzu giriniz: "))

if user_score > 100:
    print("abartma, gecerli not gir (0 - 100)")
else:
    grade = not_getir(user_score)
    print(f"Notunuz: {grade}")   
    
    
    
    
    
    
    
    
    
    
    
    
    
    
deneme = 1 
print(deneme)

yeni = "merhaba" 
print(yeni)

cars = {
    "araba1" : {
        "marka" : "toyota", 
        "year" : 2000
    }, 
    "araba2" : {
        "marka" : "ford", 
        "year" : 2022
    }, 
    "araba3" : {
        "marka" : "bmw", 
        "year": 2004
    }, 
}

print(cars)


firstdict = {
    "marka" : "Ford",
    "model" : "Mustang",
    "year": 1964
}

print(firstdict)


cars = {
    "araba1" : {
        "marka" : "toyota",
        "year" : 2000
    },
    "araba2" : {
        "marka" : "ford", 
        "year" : 2002
    },
    "araba3" : {
        "marka" : "bmw",
        "year" : 2002
    },
}
print(cars)



yeniliste = ["CS", "101", "batak", "LoL", "Valorant", "Rust"]
if "batak" in yeniliste:
    print("evet, bu listede")



sehir = ["Istanbul", "Ankara", "Izmir", "Bursa", "Adana"]
newlist = []

for x in sehir:
    if "a" in x: 
        newlist.append(x)
print(newlist)

thisdict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year" : 1964
}

print(thisdict)


cars = {
    "araba1" : {
        "marka" : "toyota",
        "year" : 2000
    },
    "araba2" : {
        "marka": "ford",
        "year" : 2001
    },
    "araba3" : { 
        "marka" : "bmw",
        "year" : 2002
    },
}
print(cars)



def merhaba():
    global b 
    b = "harika"
merhaba()
print("Python" + b)

ilkliste = ["elma", "armut", "muz", "karpuz"]
print(ilkliste)
print(ilkliste[:2])
print(ilkliste[1])
print(ilkliste[0])
print(ilkliste[2])


ilkliste = ["elma", "armut", "muz", "karpuz"]
print(ilkliste[:2])
print(ilkliste[:3])
print(ilkliste[1])
print(ilkliste[2])
