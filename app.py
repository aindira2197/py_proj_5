n = int(input("Son kiriting: "))

faktorial = 1

if n < 0:
    print("Manfiy son uchun faktorial mavjud emas")
else:
    for i in range(1, n + 1):
        faktorial = faktorial * i

    print(n, "ning faktoriali:", faktorial)
