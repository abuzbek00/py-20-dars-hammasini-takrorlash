baho = int(input("Test bahosini kiriting: "))

if baho < 0 or baho > 100:
    print("Test bahosi xato")
elif baho >= 90:
    print("Sizning bahoyingiz A")
elif baho >= 80:
    print("Sizning bahoyingiz B")
elif baho >= 70:
    print("Sizning bahoyingiz C")
elif baho >= 60:
    print("Sizning bahoyingiz D")
else:
    print("Sizning bahoyingiz F")