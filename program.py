from candidate import Candidate
import bisect
from collections import deque

class Program:
    def __init__(self, code:str, capacity:int ,meritList: list[Candidate] = []):
        self.code = code
        self.meritList = meritList
        self.waitList : list[Candidate] = []
        self.capacity = capacity

    def sortMeritList(self):
        self.meritList.sort()

    def addWaitList(self, cand: Candidate, Q: deque):
        if(len(self.waitList) < self.capacity):
            bisect.insort(self.waitList, cand)     ##hence waitList is always sorted based on CRL
            cand.allotedProgram = self
        elif(len(self.waitList) == self.capacity and cand.getCRL() < self.waitList[self.capacity -1].getCRL()):
            c = self.waitList.pop(self.capacity-1)
            c.allotedProgram = None
            c.nextChoice(Q)
            bisect.insort(self.waitList, cand)
            cand.allotedProgram = self
        else:
            for i in range(len(self.waitList) - 1, -1, -1):
                item = self.waitList[i]
                if item.getCRL() == cand.getCRL():
                    item.nextChoice(Q)
                    item.allotedProgram = None       
                    self.waitList.pop(i)

            cand.allotedProgram = None
            cand.nextChoice(Q)

    def __repr__(self):
        return f"Name: {self.code}, Strength={str(self.capacity)}, Candidates: {str(self.waitList)}"