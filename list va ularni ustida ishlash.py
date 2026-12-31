sonlar = []

s1 = int(input("birinchi sonni kiriting: "))
s2 = int(input("ikkinchi sonni kiriting: "))
s3 = int(input("uchinchi sonni kiriting: "))
s4 = int(input("tortinchi sonni kiriting: "))
s5 = int(input("beshinchi sonni kiriting: "))

sonlar.append(s1)
sonlar.append(s2)
sonlar.append(s3)
sonlar.append(s4)
sonlar.append(s5)

ortacha = sum(sonlar) / len(sonlar)
eng_katta = max(sonlar)
eng_kichik = min(sonlar)

print("Ro'yxatning ortacha qiymati: " ,ortacha )
print("Ro'yxat elementlarining eng katta qiymati:", eng_katta)
print("Ro'yxat elementlarining eng kichik qiymati:", eng_kichik)

Value = [ortacha, eng_katta, eng_kichik]
print("Qiymatlar ro'yxati", Value)