n = int(input("nechta son kirtishni xoxlaysiz: "))

juftlar = []

for i in range(n):
   son = int(input(f"{i+1}-sonni kirting: "))

   if son % 2 == 0:
      juftlar.append(son)

soni = len(juftlar)
ortachasi = sum(juftlar) / len(juftlar)

print("\n juftlar sonlarning ortachasi: ",ortachasi)
print("juftlar sonlar soni: ",soni)

if soni > 0:
   ortacha = sum(juftlar) / soni
else:
   print("royxatda juft son mavjud emas")
