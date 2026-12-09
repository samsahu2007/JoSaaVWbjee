import pytest
from candidate import Candidate
from program import Program
from allocator import Allocator
import random

random.seed(42)  

@pytest.fixture
def createProgram():
    p1 = Program("MECH", 1)
    p2 = Program("CST", 1)
    p3 = Program("EE", 1)

    return [p1, p2, p3]

@pytest.fixture
def createProgram2():
    cllg = ["IITM", "IITB", "IITK", "IITKGP", "IITD", "NITW", "NITK", "NITD"]
    branchSeats = [("CST", 30), ("EE", 50) , ("ETC", 50), ("MECH", 80), ("CIVIL", 80)]
    programs=[]
    for insti in cllg:
        for item in branchSeats:
            programs.append(Program(str(insti+" "+item[0]), item[1]))

    return programs

@pytest.fixture
def createUsers(createProgram):
    p1, p2, p3 = createProgram

    c1 = Candidate("023", 1400, [p1, p2, p3])
    c2 = Candidate("027", 1500, [p2, p1, p3])
    c3 = Candidate("021", 1700, [p3, p1, p2])
    c4 = Candidate("013", 1800, [p2, p3, p1])
    c5 = Candidate("025", 1200, [p3, p2, p1])
    c6 = Candidate("029", 1100, [p1, p3, p2])

    return {c1, c2, c3, c4, c5, c6}

@pytest.fixture
def createUsers2(createProgram2):
    A : set[Candidate] = set()

    programs = createProgram2
    for i in range(0, 10000):
        c = Candidate(str(i+1), 1+ 2*i , random.sample(programs, k=4))
        A.add(c)

    return A

def checkMinCutOff(A, ProgramList):
    progCutOff = {}
    for candidate in A:
        program = candidate.allotedProgram
        if program:
            if program in progCutOff and candidate.getCRL() > progCutOff[program]:
                progCutOff[program] = candidate.getCRL()
            elif program not in progCutOff:
                progCutOff[program] = candidate.getCRL()

    for prog in ProgramList:
        if prog.minCutOff :
            assert prog.minCutOff == progCutOff[prog]
        elif not prog.minCutOff:
            assert prog not in progCutOff

def checkFairness(A: set[Candidate], alloc : Allocator):
    for item in A:
            if item.allotedProgram:
                assert item.allotedProgram in item.getPrefList()
                for i in range(0, item.index):
                    assert item.prefList[i].minCutOff is not None
                    assert item.prefList[i].minCutOff < item.getCRL()
            else:
                for i in range(0, len(item.prefList)):
                    assert item.prefList[i].minCutOff is not None
                    assert item.prefList[i].minCutOff < item.getCRL()

def checkVacancies(programs):    
    """Checks after a round of seat allocation whether each program is not oversubscribed"""
    for program in programs:
        assert program.getVacancies() >= 0

def test1(createProgram, createUsers):
    programs = createProgram

    A = createUsers
    alloc = Allocator(A, programs)
    alloc.doRoundAllocation()

    checkMinCutOff(A, programs)
    checkFairness(A, alloc)
    checkVacancies(programs) 
    alloc.reset()

def test2(createProgram2, createUsers2):
    programs = createProgram2
    
    A = createUsers2
    alloc = Allocator(A, programs)
    alloc.doRoundAllocation()

    checkMinCutOff(A, programs)
    checkFairness(A, alloc)
    checkVacancies(programs)
    alloc.reset()

def testZeroSeatPrograms(createUsers):
    with pytest.raises(ValueError):
        Program("IITM CST", 0)

def testDuplicates(createProgram, createUsers):
    p1, p2, p3 = createProgram
    users = createUsers
    users.add(Candidate("045", 1200, [p2,p1,p3]))

    A = createUsers
    with pytest.raises(ValueError):
        Allocator(A, [p1, p2, p3])

def testResetAlloc(createProgram2, createUsers2):
    programs = createProgram2
        
    A = createUsers2
    alloc = Allocator(A, programs)
    alloc.doRoundAllocation()

    checkMinCutOff(A, programs)
    
    alloc.reset()
    for candidate in A:
        assert candidate.index == 0
        assert candidate.allotedProgram == None

    for program in programs:
        assert program.waitList == []