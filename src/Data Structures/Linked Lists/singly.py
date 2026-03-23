class Node:
    def __init__(self,data,next=None):
        self.data=data
        self.next=next

class Singly:
    def __init__(self,head=None):
        self.head=head
    
    def insertBeg(self,value):
        temp=Node(value)
        if self.head==None:
            self.head=temp
            return
        temp.next=self.head
        self.head=temp

    def insertEnd(self,value):
        temp=Node(value)

        if self.head==None:
            self.head=temp
            return
        
        t1=self.head
        while t1.next!=None:
            t1=t1.next
        t1.next=temp

    def insertMid(self,value,pos):
        temp=Node(value)
        t1=self.head
        if self.head==None:
            self.head=temp
            return
        
        while t1 is not None and t1.data!=pos:
            t1=t1.next
        if t1 is None:
            print("U reached the end")
            return
        if t1.data==pos:
            temp.next=t1.next
            t1.next=temp


    def delete(self, value):
        if self.head is None:
            print("LL is Empty")
            return

        
        if self.head.data == value:
            self.head = self.head.next
            return

        t1 = self.head
        prev = None

        while t1 is not None and t1.data != value:
            prev = t1
            t1 = t1.next

        if t1 is None:
            print("Value not found")
            return
        if t1.data == value:
            prev.next = t1.next
            t1.next = None






    def printLL(self):
        if self.head==None:
            print("LL empty")
            return
        t1=self.head
        while t1 !=None:
            print(t1.data, end="-->")
            t1=t1.next
        print("None")

    
       
        

s=Singly()
s.insertBeg(5)
s.insertEnd(6)
s.insertEnd(9)
s.insertMid(7,6)
s.insertMid(8,7)
s.delete(6)
s.printLL()