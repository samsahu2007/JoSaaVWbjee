class Candidate:
    def __init__(self, regN:str, CRL:int):
        self.registration = regN
        self.CRL = CRL

    def getReg(self):
        return self.registration

    def getCRL(self):
        return self.CRL

    def setReg(self, regN:str):
        self.registration = regN

    def setCRL(self, CRL:int):
        self.CRL=CRL

    