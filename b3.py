
gap = input(" gap kiriting: ")

sozlar = gap.split()

sozlar_soni = len(sozlar)


eng_uzun = max(sozlar, key=len) if sozlar else ""


teskari_gap = " ".join(sozlar[::-1])

print("\nSo'zlar soni:", sozlar_soni)
print("Eng uzun so'z:", eng_uzun)
print("Teskari tartibdagi so'zlar:", teskari_gap)
