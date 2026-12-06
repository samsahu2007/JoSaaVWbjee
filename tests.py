import pytest
from candidate import Candidate
from program import Program

@pytest.fixture
def createProgram():
    p1 = Program("MECH", 1)
    p2 = Program("CST", 1)
    p3 = Program("EE", 1)

@pytest.fixture
def createUsers(createProgram):
    c1 = Candidate("023", 1400, [p1, p2, p3])
    c2 = Candidate("027", 1500, [p2, p1, p3])
    c3 = Candidate("021", 1700, [p3, p1, p2])
    c4 = Candidate("013", 1800, [p2, p3, p1])
    c5 = Candidate("025", 1200, [p3, p2, p1])
    c6 = Candidate("029", 1100, [p1, p3, p2])
    c7 = Candidate("035", 1200, [p1, p2, p3])