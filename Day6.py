#compress a string by replace consecutive characters with their counts
# s = "aaabbbcccc"
# res = ""
# i = 0
# while i < len(s):
#     count = 1
#     while i + 1 < len(s) and s[i] == s[i + 1]:
#         i += 1
#         count += 1
#     res += s[i] + str(count)
#     i += 1
# print(res)


#reverse each word in the string
# s = input("Enter string: ")
# result = ' '.join(word[::-1] for word in s.split())
# print(result)


##...............ABSTRACTION.............##
# from abc import ABC,abstractmethod
# class Help4code(ABC):
#     @abstractmethod
#     def training(self):
#         pass
#     @abstractmethod
#     def placement(self):
#         pass
    
# class Ashish(Help4code):
#     def training(self):
#         print("C,C++,Java")
#     def placement(self):
#         print("Java placement")
        
# class Ankush(Help4code):
#     def training(self):
#         print("Python | DJango")
#     def placement(self):
#         print("Python placement student")
        
# class Prashant(Help4code):
#     def training(self):
#         print("Machine learning")
#     def placement(self):
#         print("Data science placement")

# obj1=Ashish()
# obj1.training()
# obj1.placement()

# obj2=Ankush()
# obj2.training()
# obj2.placement()

# obj3=Prashant()
# obj3.training()


# from abc import ABC,abstractmethod
# class Irctc(ABC):
#     @abstractmethod
#     def bookTicket(self):
#         pass
    
# class MakeMyTrip(Irctc):
#      def bookTicket(self):
#          print("==========================")
#          print("Welcome to MakeMyTrip.com  ")
#          source=input("Enter source=")
#          destination=input("Enter destination=")
#          date=input("Enter date=")
#          print("===========================")
         
# class GoIbibo(Irctc):
#      def bookTicket(self):
#          print("Welcome to GOIBIBO.com  ")
#          source=input("Enter source=")
#          destination=input("Enter destination=")
#          date=input("Enter date=")
        
        
# class Yatra(Irctc):
#      def bookTicket(self):
#          print("Welcome to Yatra.com  ")
#          source=input("Enter source=")
#          destination=input("Enter destination=")
#          date=input("Enter date=")
         
# m=MakeMyTrip()
# m.bookTicket()
# g=GoIbibo()
# g.bookTicket()
# y=Yatra()
# y.bookTicket()
        
        
##...........Encapsulation...............##
# class Base:
#     def __init__(self):
#         print("parent class contructor called")
#         self.a="Harsha"
#         self.__c="Ashish"
        
# class Derived(Base):
#     def __init__(self):
#         # calling contructor of base class
#         Base.__init__(self)
#         # print("Calling private member of base class")
#         # print(self.a)
#         # print(self.__c)
# # obj1=Derived()
# # print(obj1.a)
# # print(obj1.__c)
# obj2=Base()
# print(obj2.a) #accesible
# print(obj2.__c) # not accesible

# class rbi:
#     #declaring public method
#     def publicpolicy(self):
#         print("check the public policy in rbi")
#     #declaring private method
#     def __privatepolicy(self):
#         print("there is some private policy which is not accessible for public")

# class sbi(rbi):
#     def __init__(self):#first sbi class const called
#         rbi.__init__(self)#second parent class constr called
#     def callingpublicmethod(self):#child class public method
#         print("\n inside child class")#
#         self.publicpolicy()#calling parent class public method
#     def callingprivatemethod(self):#child class public method
#         self.__privatepolicy()#calling parent class private method
        
# obj1=sbi()
# obj1.callingpublicmethod()
# obj1.callingprivatemethod()
# obj1.publicpolicy()
# obj1.__privatepolicy()
# obj2=rbi()  
# obj2.publicpolicy()
# obj2.__privatepolicy()
# obj2=rbi()
# obj2.publicpolicy()
# obj2._rbi__privatepolicy()    


# Read input
# n = int(input("Enter number of elements: "))
# arr = list(map(int, input("Enter elements: ").split()))
# # Separate even and odd numbers
# even = []
# odd = []
# for num in arr:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)
# # Combine even + odd
# result = even + odd
# Print output
# print("Output:")
# print(*result)

###==============STACK==============###
#STACK IMPLEMENTATION WITHOUT SIZE LIMIT
# import sys
# class Stack:
#     def __init__(self):
#         self.stackList=[]
        
#     def push(self,value):
#         self.stackList.append(value)
        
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
        
# stackObj = Stack()
        
        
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
        
        