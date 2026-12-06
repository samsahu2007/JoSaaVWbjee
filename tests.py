import pytest
from candidate import Candidate
from program import Program
from allocator import Allocator
import random

@pytest.fixture
def createProgram():
    p1 = Program("MECH", 50)
    p2 = Program("CST", 30)
    p3 = Program("EE", 40)

    return [p1, p2, p3]

@pytest.fixture
def createUsers(createProgram):
    p1, p2, p3 = createProgram

    c1 = Candidate("023", 1400, [p1, p2, p3])
    c2 = Candidate("027", 1500, [p2, p1, p3])
    c3 = Candidate("021", 1700, [p3, p1, p2])
    c4 = Candidate("013", 1800, [p2, p3, p1])
    c5 = Candidate("025", 1200, [p3, p2, p1])
    c6 = Candidate("029", 1100, [p1, p3, p2])
    c7 = Candidate("035", 1200, [p1, p2, p3])

    return {c1, c2, c3, c4, c5, c6, c7}

@pytest.fixture
def createUsers2(createProgram):
    A : set[Candidate] = set()

    programs = createProgram
    for i in range(0, 10000):
        c = Candidate(str(i+1), 1000+ 2*i , random.sample(programs, k=3))
        A.add(c)

    return A

def checkFairness(A: set[Candidate], alloc : Allocator):
    for item in A:
            if item.allotedProgram:
                for i in range(0, item.index):
                    assert item.prefList[i].minCutOff is not None
                    assert item.prefList[i].minCutOff <= item.getCRL()
            else:
                for i in range(0, len(item.prefList)):
                    assert item.prefList[i].minCutOff is not None
                    assert item.prefList[i].minCutOff < item.getCRL()

def test1(createProgram, createUsers):
    programs = createProgram

    A = createUsers
    alloc = Allocator(A)
    alloc.doRoundAllocation()

    checkFairness(A, alloc)

def test2(createProgram, createUsers2):
    programs = createProgram
    
    A = createUsers2
    alloc = Allocator(A)
    alloc.doRoundAllocation()
    
    checkFairness(A, alloc)