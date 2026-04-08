# import sys
# class Stack:
#     def __init__(self,stackSize): #parameterize constructor
#         self.stackList=[]
#         self.stackSize=stackSize
        
#     def isFull(self):
#         if len(self.stackList)==self.stackSize:
#             return True
#         else:
#             return False
        
#     def push(self,value):
#         if self.isFull():
#             print("stack is full")
#         else:
#              self.stackList.append(value)
        
#     def displayStack(self):
#         print("--------------------")
#         print(self.stackList)
#         print("--------------------")
        
#     def isEmpty(self):
#         if self.stackList==[]:
#             return True
#         else:
#             return False
        
#     def pop(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stackList.pop()
        
#     def deleteStack(self):
#         self.stackList=None
#         return "stack is deleted"
    
#     def peek(self):
#         if self.isEmpty():
#             return "stack is empty"
#         else:
#             return self.stackList[-1]
        
# size=int(input("enter the size of stack="))      
# stackObj = Stack(size)
        
# while True:
    
#     print("1.push element in stack:")
#     print("2.display stack element:")
#     print("3.Check isEmpty:")
#     print("4.pop operation:")
#     print("5.delete stack")
#     print("6.peek")
#     print("7.exit")

#     choice=int(input("enter your choice"))
#     if choice == 1:
#         val=int(input("enter the value for stack:"))
#         stackObj.push(val)
#     elif choice==2:
#         stackObj.displayStack()
#     elif choice==3:
#         print(stackObj.isEmpty())
#     elif choice==4:
#          print(stackObj.pop())
#     elif choice==5:
#         print(stackObj.deleteStack())
#     elif choice==6:
#         print(stackObj.peek())
#     elif choice==7:
#         sys.exit()
        
    
##Simple game playing
# Tower of Hanoi Game
# import time
# class Tower:
#     def __init__(self):
#         print("WELCOME TO TOWER OF HANOI GAME")
#         print()

#         print("Given Problem  A = [3,2,1]    B = []    C = []")
#         print()

#         print("Expected Output  A = []    B = []    C = [3,2,1]")
#         print()

#         self.A = []
#         self.B = []
#         self.C = []

#     def tower(self, n):
#         # Initialize tower A
#         for i in range(n, 0, -1):
#             self.A.append(i)

#         print("Initial State:")
#         print("A =", self.A, "B =", self.B, "C =", self.C)
#         print()

#         self.solve(n, self.A, self.B, self.C, 'A', 'B', 'C')

#     def solve(self, n, source, helper, destination, s, h, d):
#         if n == 1:
#             disk = source.pop()
#             destination.append(disk)
#             print(f"Move disk {disk} from {s} to {d}")
#             print("A =", self.A, "B =", self.B, "C =", self.C)
#             print()
#             time.sleep(1)
#             return

#         self.solve(n-1, source, destination, helper, s, d, h)

#         disk = source.pop()
#         destination.append(disk)
#         print(f"Move disk {disk} from {s} to {d}")
#         print("A =", self.A, "B =", self.B, "C =", self.C)
#         print()
#         time.sleep(1)

#         self.solve(n-1, helper, source, destination, h, s, d)


# # Run Program
# t = Tower()
# n = int(input("Enter number of disks: "))
# t.tower(n)



