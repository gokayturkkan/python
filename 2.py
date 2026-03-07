def asallari_listele(n):
    asal_mi = [True] * (n + 1)
    asal_mi[0] = asal_mi[1] = False
    p = 2
    while (p * p <= n):
        if asal_mi[p] == True:
            for i in range(p * p, n + 1, p):
                asal_mi[i] = False
        p += 1
    return [i for i, asal in enumerate(asal_mi) if asal]
limit = int(input("Sayı gir "))
sonuc = asallari_listele(limit)

print(f"\n1 ile {limit} arasındaki asal sayılar ({len(sonuc)} tane):")
print(sonuc)
