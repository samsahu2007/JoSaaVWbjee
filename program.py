from candidate import Candidate
import bisect

class Program:
    def __init__(self, code:str, capacity:int ,meritList: list[Candidate] = []):
        self.code = code
        self.meritList = meritList
        self.waitList : list[Candidate] = []
        self.capacity = capacity

    def sortMeritList(self):
        self.meritList.sort()

    def addWaitList(self, cand: Candidate):
        if(self.waitList.count() < self.capacity):
            bisect.insort(self.waitList, cand)     ##hence waitList is always sorted based on CRL
            cand.allotedProgram = self
        else:
            for i in range(len(self.waitList) - 1, -1, -1):
                item = self.waitList[i]
                if item.getCRL() == cand.getCRL():
                    item.nextChoice()
                    item.allotedProgram = None       
                    self.waitList.pop(i)

            cand.allotedProgram = None
            cand.nextChoice()
