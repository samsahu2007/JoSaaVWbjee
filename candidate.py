from __future__ import annotations
from typing import TYPE_CHECKING
from collections import deque

if TYPE_CHECKING:
    from program import Program  # Only runs in your IDE/type-checker, sk

class Candidate:
    def __init__(self, regN:str, CRL:int, pref:list[Program] | None = None):
        self.registration = regN
        self.CRL = CRL
        self.prefList = pref if pref is not None else []
        self.index = 0
        self.allotedProgram :Program = None

    def reset(self):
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

    def nextChoice(self, Q: deque[Program]):
        self.index+=1
        if(self.prefList and self.index<len(self.prefList)):
            Q.append((self, self.prefList[self.index]))
        else:
            self.allotedProgram = None

    # def __str__(self):
    #     return self.registration + str(self.CRL) + str(self.allotedProgram)

    def __repr__(self) -> str:
        return f"Candidate({self.registration}, CRL={self.CRL}, Program={self.allotedProgram.code if (self.allotedProgram!=None) else "None"})"
    