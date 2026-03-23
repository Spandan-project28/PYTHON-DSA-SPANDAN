class Dequeue:
    def __init__(self):
        self.dq=[]

    def isEmpty(self):
        return len(self.dq)==0
    
    def appendItem(self,value):
        self.dq.append(value)

    def insertFront(self, value):
        self.dq.insert(0,value)

    def deleteItem(self):
        if not self.isEmpty():
            self.dq.pop(0)

    def deleteFromEnd(self):
        if not self.isEmpty():
            self.dq.pop()


    def printDQ(self):
        print(self.dq)


dq=Dequeue()
dq.insertFront(1)
dq.appendItem(2)
dq.appendItem(3)
dq.appendItem(4)
dq.appendItem(5)
dq.printDQ()
dq.deleteFromEnd()
dq.printDQ()
dq.deleteItem()
dq.printDQ()

