davlatlar = [

    "'Ozbekiston",
    "Hindiston",
    "Canada",
    "Germaniya",
    "Koreya",
    "Italiya",
]

print("Mavjud royxat", davlatlar)

davlatlar.pop(4)
davlatlar.pop(2)

print("natija ro'yxat", davlatlar)

davlat_nomi = input("davlat nomini kiriting : ")
if davlat_nomi in davlatlar :
    davlatlar.remove(davlat_nomi)
else:
    print("bunday davlat royxatda yoq")

print("qolgan davlatlar ro'yxati : " , davlatlar)