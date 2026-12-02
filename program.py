from candidate import Candidate

class Program:
    def __init__(self, code:str, meritList: list[Candidate] = []):
        self.code = code
        self.meritList = meritList
        self.waitList : list[Candidate] = []

    def sortMeritList(self):
        self.meritList.sort()

    