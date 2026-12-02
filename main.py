from program import Program
from candidate import Candidate
from collections import deque

p1 = Program("MECH", 1)
p2 = Program("CST", 1)
p3 = Program("EE", 1)

c1 = Candidate("023", 1400, [p1, p2, p3])
c2 = Candidate("027", 1500, [p2, p1, p3])
c3 = Candidate("021", 1700, [p3, p1, p2])
c4 = Candidate("013", 1800, [p2, p3, p1])
c5 = Candidate("025", 1200, [p3, p2, p1])
c6 = Candidate("029", 1100, [p1, p3, p2])
c7 = Candidate("035", 1200, [p1, p2, p3])

A = {c1, c2, c3, c4, c5, c6, c7}

Q: deque[(Candidate, Program)] = deque()
for items in A:
    Q.append((items, items.prefList[items.index]))

i_x=0
while len(Q)!=0:
    c, p = Q.popleft()
    p.addWaitList(c, Q)
    i_x+=1
    if(i_x==6):
        print(p1)
        print(p2)
        print(p3)

for item in A:
    print(item)

print(p1)
print(p2)
print(p3)