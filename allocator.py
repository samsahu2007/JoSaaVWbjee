from candidate import Candidate
from program import Program
from collections import deque

class Allocator:
    def __init__(self, A: set[Candidate] | None = None, programs: list[Program] | None = None):
        self.checkDuplicates(A)
        self.A = A if A is not None else set()
        self.Q: deque[(Candidate, Program)] = deque()
        self.programs = programs if programs is not None else []

    def checkDuplicates(self, A):
        rankCount = set()
        for cand in A:
            if cand.getCRL() in rankCount:
                raise ValueError("Two candidates with same rank found")
            else:
                rankCount.add(cand.getCRL())

    def populateQ(self):
        for items in self.A:
            if items.prefList:
                self.Q.append((items, items.prefList[items.index]))

    def doRoundAllocation(self):
        for program in self.programs:
            program.prevMinCutOff = program.minCutOff
        self.populateQ()
        i_x=0
        while len(self.Q)!=0:
            c, p = self.Q.popleft()
            p.addWaitList(c, self.Q)
            i_x+=1

    def reset(self):
        for program in self.programs:
            program.reset()
        for cand in self.A:
            cand.reset()