class avtomobil :
    def __init__(self,nomi,rangi,rusumi,narxi,yili):
        self.nomi = nomi
        self.rangi = rangi
        self.rusumi = rusumi
        self.narxi = narxi
        self.yili = yili
    def info(self) :
        return f"nomi:{self.nomi},Rangi:{self.rangi},rusumi:{self.rusumi}narxi: {self.narxi}, yili : {self.yili},"
avtomobilim = avtomobil("w 214", "qora", "mercedes", "200 000$", "2000")
print(avtomobilim.info())