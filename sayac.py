import random

print("Sayı Tahmin Oyunu")
print("1 ile 10 arasında bir sayı tuttum.")

tutulan = random.randint(1, 10)

tahmin = int(input("Tahminin nedir? "))

if tahmin == tutulan:
    print("Doğru bildin!")
else:
    print("Yanlış.")
    print("Doğru sayı:", tutulan)