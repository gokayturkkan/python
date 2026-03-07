n = int(input("Üst sinir gir: "))

print("Asal sayilar:")

for sayi in range(2, n + 1):
    asal = True
    for i in range(2, int(sayi ** 0.5) + 1):
        if sayi % i == 0:
            asal = False
            break
      if asal:
        print(sayi)