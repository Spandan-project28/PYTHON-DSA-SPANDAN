class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    
class Circular:
    def __init__(self,head=None):
        self.head=head

    def insertBeg(self,value):
        temp=Node(value)
        if self.head is None:
            self.head=temp
            temp.next=self.head
            return
        t1=self.head
        while t1.next is not self.head:
            t1=t1.next
        temp.next=self.head
        self.head=temp
        t1.next=self.head

    def insertEnd(self,value):
        temp =Node(value)
        if self.head is None:
            self.head=temp
            temp.next=self.head
            return

        t1=self.head
        while t1.next is not self.head:
            t1=t1.next
        t1.next=temp
        temp.next=self.head

    def insertMid(self, value, pos):
        temp=Node(value)
        if self.head is None:
            self.head=temp
            temp.next=self.head
            return
        
        t1=self.head
        while t1.next is not self.head and t1.data!=pos:
            t1=t1.next
        if t1.data == pos:
            temp.next = t1.next
            t1.next = temp
        else:
            print("Value not found")

        


    def printLL(self):
        if self.head is None:
            print("Empty")
            return

        t1 = self.head

        while t1.next != self.head:
            print(t1.data, end="-->")
            t1 = t1.next

        print(t1.data, end="-->")
        print("HEAD")
        

c=Circular()

c.insertBeg(1)
c.insertEnd(3)
c.insertEnd(4)
c.insertEnd(6)
c.insertMid(2,1)
c.insertMid(5,4)    

c.printLL()