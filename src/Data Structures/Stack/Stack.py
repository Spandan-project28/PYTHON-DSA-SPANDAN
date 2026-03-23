class Stack:
    def __init__(self):
        self.stk=[]

    def isEmpty(self):
        return len(self.stk)==0
    
    def push(self,value):
        self.stk.insert(0, value)

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty");
            return
        self.stk.pop(0)

    def peek(self):
        if self.isEmpty():
            print("Stack Empty")
            return
        print(self.stk[0])
        
    def printStk(self):
        print(self.stk)


s=Stack()
s.push(1)
s.push(2)
s.push(3)
s.pop()
s.peek()
s.printStk()
            
