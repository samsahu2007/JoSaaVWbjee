from candidate import Candidate
import bisect
from collections import deque

class Program:
    def __init__(self, code:str, capacity:int ,meritList: list[Candidate] | None = None):
        self.code = code
        self.meritList = meritList
        self.waitList : list[Candidate] = []
        if(capacity <= 0):
            raise ValueError("Capacity of a program cannot be less than equal to zero.")
        self.capacity = capacity
        self.prevMinCutOff = None

    def reset(self):
        self.prevMinCutOff = self.minCutOff
        self.waitList = []

    @property
    def minCutOff(self):
        return self.waitList[-1].CRL if self.waitList else None

    def sortMeritList(self):
        self.meritList.sort()

    def addWaitList(self, cand: Candidate, Q: deque):
        """
        WARNING: Since we remove same rank holders if sufficient seats are not there, this 
        implementation cant handle same rank holders withput causing justifiable envy. Other
        option is to introduce supernumerary seats.
        """
        bisect.insort(self.waitList, cand)     ##hence waitList is always sorted based on CRL
        cand.allotedProgram = self
        cutoff = self.prevMinCutOff if self.prevMinCutOff else 0
        while(len(self.waitList) > self.capacity and self.waitList[-1].getCRL() > (cutoff)):
            c = self.waitList.pop()
            c.allotedProgram = None
            c.nextChoice(Q)

    def getVacancies(self):
        return self.capacity - len(self.waitList)

    def __repr__(self):
        return f"Name: {self.code}, Strength={str(self.capacity)}, Candidates: {str(self.waitList)}, MinCutOff: {str(self.minCutOff)}"