from candidate import Candidate
from program import Program
from collections import deque

class Allocator:
    def __init__(self, A: set[Candidate] | None = None):
        self.A = A if A is not None else set()
        self.Q: deque[(Candidate, Program)] = deque()

    def populateQ(self):
        for items in self.A:
            if items.prefList:
                self.Q.append((items, items.prefList[items.index]))

    def doRoundAllocation(self):
        self.populateQ()
        i_x=0
        while len(self.Q)!=0:
            c, p = self.Q.popleft()
            p.addWaitList(c, self.Q)
            i_x+=1

    def reset(self):
        for cand in self.A:
            if cand.allotedProgram:
                cand.allotedProgram.waitList.remove(cand)
            cand.reset()