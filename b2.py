
n = int(input("Nechta son kiritmoqchisiz?: "))
sonlar = []


for i in range(n):
    son = int(input(f"{i+1}-sonni kiriting: "))
    sonlar.append(son)

teskari = sonlar[::-1]


osish = sorted(sonlar)
kamayish = sorted(sonlar, reverse=True)


print("\nAsl ro'yxat:", sonlar)
print("Teskari tartibda ([::-1]):", teskari)
print("O'sish tartibida:", osish)
print("Kamayish tartibida:", kamayish)
