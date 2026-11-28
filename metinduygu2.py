import re

print("akilli metin analiz robotu ")
print("---------------")

metin = input("bir metin yaz: ")

harf_sayisi = sum(1 for h in metin if h.isalpha())
rakam_sayisi = sum(1 for h in metin if h.isdigit())
bosluk_sayisi = metin.count(" ")
kelime_sayisi = len(metin.split())

buyuk_harf = sum(1 for h in metin if h.isupper())
kucuk_harf = sum(1 for h in metin if h.islower())

emoji_sayisi = len(re.findall(
    "[\U0001F600-\U0001F64F"
    "\U0001F300-\U0001F5FF"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F]",
    metin
))

pozitif = ["iyi", "mutlu", "harika", "super", "guzel", "mukemmel"]
negatif = ["kotu", "uzgun", "nefret", "berbat", "agla"]

ofke = ["sinir", "kizgin", "ofkeli", "bagir", "kizginim"]
saskinlik = ["vay", "inanamiyorum", "saka", "gercekten", "oha"]

duygu = " Nötr"

for kelime in metin.lower().split():
    if kelime in pozitif:
        duygu = " Pozitif"
        break
    elif kelime in negatif:
        duygu = " Negatif"
        break
    elif kelime in ofke:
        duygu = " Öfkeli"
        break
    elif kelime in saskinlik:
        duygu = " Şaşkın"
        break

if buyuk_harf > kucuk_harf and buyuk_harf > 5:
    bagirma = "🔊 Bagiriyor!"
else:
    bagirma = "Normal"


if "?" in metin:
    tur = "❓ Soru cümlesi"
elif "!" in metin:
    tur = "❗ Ünlem cümlesi"
else:
    tur = "💬 Düz cümle"

print("\n📊 ANALIZ SONUCU")
print("-----------------")
print("Kelime sayisi:", kelime_sayisi)
print("Harf sayisi:", harf_sayisi)
print("Rakam sayisi:", rakam_sayisi)
print("Emoji sayisi:", emoji_sayisi)
print("Buyuk harf:", buyuk_harf)
print("Kucuk harf:", kucuk_harf)
print("Cumle tipi:", tur)
print("Duygu:", duygu)
print("Durum:", bagirma)

print("\n✅ Analiz tamamlandi.")
