def orta_arifmetik(sonlar):
    return sum(sonlar) / len(sonlar)


sonlar = []
for i in range(1, 6):
    son = float(input(f"{i}-sonni kiriting: "))
    sonlar.append(son)

print(f"5 sonning o'rtachasi: {orta_arifmetik(sonlar)}")