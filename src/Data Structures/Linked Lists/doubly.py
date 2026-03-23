class Node:
    def __init__(self,data,prev=None,next=None):
        self.data=data
        self.prev=prev
        self.next=next

class Doubly:
    def __init__(self, head=None):
        self.head=head


    def insertBeg(self,value):
        temp=Node(value)
        if self.head is None:
            self.head=temp
            return
        temp.next=self.head
        self.head.prev=temp
        self.head=temp
    
    def insertEnd(self, value):
        temp=Node(value)
        if self.head is None:
            self.head=temp
            return
        t1=self.head
        while t1.next is not None:
            t1=t1.next
        t1.next=temp
        temp.prev=t1

    def insertMid(self,value,pos):
        temp=Node(value)
        if self.head is None:
            self.head=temp
            return
        t1=self.head
        while t1 is not None and t1.data!=pos:
            t1=t1.next
        if t1 is None:
            print("No value found")
            return
        
        temp.next=t1.next
        temp.prev=t1
        
        if t1.next is not None:
            t1.next.prev = temp
        t1.next=temp

    def delete(self, value):
        if self.head is None:
            print("LL is Empty")
            return
        t1=self.head
        while t1 is not None and t1.data!=value:
            t1=t1.next
        if t1 is None:
            print("No value found")
            return
        if t1.next is None:
            t1.prev.next= None
            return
        
        if t1 is not None:
            t1.prev.next=t1.next
            t1.next.prev=t1.prev
            t1.prev=None
            return
        

    def printLL(self):
        if self.head is None:
            print("Empty")
            return
        t1=self.head
        while t1 is not None:
            print(t1.data, end="-->")
            t1=t1.next
        print("None")

d=Doubly()
d.insertBeg(5)
d.insertEnd(7)
d.insertEnd(8)
d.insertEnd(9)
d.insertEnd(10)
d.insertMid(6,5)
d.delete(10)
d.printLL()