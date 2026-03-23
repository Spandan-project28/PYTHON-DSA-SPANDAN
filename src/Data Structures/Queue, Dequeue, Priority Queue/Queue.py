class Queue:
    def __init__(self):
        self.q=[]
    
    def isEmpty(self):
        return len(self.q)==0
    
    def appendItem(self,value):
        self.q.append(value)

    def deleteItem(self):
        if not self.isEmpty():
            self.q.pop(0)


    def printQ(self):
        print(self.q)

q=Queue()
q.appendItem(1)
q.appendItem(2)
q.appendItem(3)
q.appendItem(4)
q.appendItem(5)
q.appendItem(6)
q.printQ()
q.deleteItem()
q.printQ()