reyting = {
    "ali" : 85 ,
    "Hasan": 76 ,
    "aziz":92 , 
    "Malika" : 54,
    "jasur" : 48,

}

for ism in list(reyting.keys()):
    if reyting[ism] < 60 :
        del reyting [ism]
print("60 balldan yuqori ball olgan talabalar : ")
for ism, ball in reyting.items():
    if ball > 60 :
        print(f"Talaba : {ism} , ball: {ball}") 