while True:
    password = input("parolni kiriting ")

    if password == "":
        print("parol bosh bolishi mumkin emas")
    elif len(password) > 20:
        print("parol juda uzun")
    elif len(password) >= 8:
        print("parolingiz qabul qilindi !")
        break
    else:
        print("parol kuchsiz")