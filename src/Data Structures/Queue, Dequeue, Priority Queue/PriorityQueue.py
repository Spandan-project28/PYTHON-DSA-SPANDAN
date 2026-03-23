class PQ:
    def __init__(self):
        self.pq=[]

    def insertElement(self,value,priority):
        index=0
        while index<len(self.pq) and self.pq[index][1] <=priority:
            index+=1
        self.pq.insert(index,(value,priority))

    def deleteElement(self):
        if len(self.pq)==0:
            print("PQ is Empty")
            return
        self.pq.pop(0)

    def printPQ(self):
        print(self.pq)

pq=PQ()
pq.insertElement("Spandan",1)

pq.insertElement("Kabir",2)

pq.insertElement("Sourab",2)

pq.insertElement("Koushik",3)

pq.insertElement("Saaj",1)

pq.printPQ()

pq.deleteElement()
pq.printPQ()


