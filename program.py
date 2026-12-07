from candidate import Candidate
import bisect
from collections import deque

class Program:
    def __init__(self, code:str, capacity:int ,meritList: list[Candidate] = []):
        self.code = code
        self.meritList = meritList
        self.waitList : list[Candidate] = []
        if(self.capacity <= 0):
            raise ValueError("Capacity of a program cannot be less than equal to zero.")
        self.capacity = capacity
        self.minCutOff = None

    def reset(self):
        self.waitList = []

    def getMinCutOff(self):
        return self.minCutOff

    def sortMeritList(self):
        self.meritList.sort()

    def addWaitList(self, cand: Candidate, Q: deque):
        """
        WARNING: Since we remove same rank holders if sufficient seats are not there, this 
        implementation cant handle same rank holders withput causing justifiable envy. Other
        option is to introduce supernumerary seats.
        """
        if(len(self.waitList) < self.capacity):
            bisect.insort(self.waitList, cand)     ##hence waitList is always sorted based on CRL
            cand.allotedProgram = self
            self.minCutOff = self.waitList[-1].getCRL() if self.waitList else None
        elif(len(self.waitList) == self.capacity and cand.getCRL() < self.waitList[self.capacity -1].getCRL()):
            c = self.waitList.pop(self.capacity-1)
            c.allotedProgram = None
            c.nextChoice(Q)
            bisect.insort(self.waitList, cand)
            cand.allotedProgram = self
            self.minCutOff = self.waitList[-1].getCRL() if self.waitList else None
        else:
            for i in range(len(self.waitList) - 1, -1, -1):
                item = self.waitList[i]
                if item.getCRL() == cand.getCRL():
                    item.nextChoice(Q)
                    item.allotedProgram = None       
                    self.waitList.pop(i)

            cand.allotedProgram = None
            cand.nextChoice(Q)
            self.minCutOff = self.waitList[-1].getCRL() if self.waitList else None

    def getVacancies(self):
        return self.capacity - len(self.waitList)

    def __repr__(self):
        return f"Name: {self.code}, Strength={str(self.capacity)}, Candidates: {str(self.waitList)}, MinCutOff: {str(self.minCutOff)}"