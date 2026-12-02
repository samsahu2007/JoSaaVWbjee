from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from program import Program  # Only runs in your IDE/type-checker, sk

class Candidate:
    def __init__(self, regN:str, CRL:int, pref:list[str]=[]):
        self.registration = regN
        self.CRL = CRL
        self.prefList = pref
        self.index = 0
        self.allotedProgram = None

    def getReg(self):
        return self.registration

    def getCRL(self):
        return self.CRL

    def setReg(self, regN:str):
        self.registration = regN

    def setCRL(self, CRL:int):
        self.CRL=CRL

    def getPrefList(self):
        return self.prefList

    def setPrefList(self, pref:list[str]):
        self.prefList = pref

    def __lt__(self, other):
        return self.CRL < other.CRL

    def nextChoice(self):
        self.index+=1
    