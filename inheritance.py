
# #INNHERITANCE
# '''
# 1. single inheritannce --> 1 parent class and 1 child class.
# 2. multiple inheritance --> 2 parentclass and1 child.
# 3. multilevel inheritance --> one child becomes parent of another class.
# 4. hierarchial inheriance --> 1 parent and multiple child.
# 5. hybrid inhertance --> combination of 2 types of inheritance.
# '''
# # 1. single inheritance.
# '''
# class parent:
#     def __init(self):
#         print('this is parent class constructer')

#     def greet(self):
#         print('this is parent class')

# class child(parent):
#     def __init__(self):
#         print("this is child class constructer.")

#     def show(self):
#         print("this is cnhild class")


# obj = child()
# obj.greet()
# obj.show()
# '''

# '''
# class factory.
# def __init__(self,nae,color):
#     self.name = name
#     self.color = colour


#  class bata(factory):
#     def __init__(self,name,color,zip,pockets)


# #multi-level inheritance

# """
# class A :  # parent class
#     def greet (self):
#         print("this is class A")


# class B(A): # child class
#     def greet (self):
#         print('this is class B')


# class C(B):
#     def details(self):
#         print("this is class C")


# obj = C()
# obj.show()
# obj.greet()
# obj.details()
# """
# ## example ::::: 2 

# """
# class CEO: # super parents
#     def __init__(self) :
#         print("this is CEO class constructer.")

# class manager (CEO) : # parent
#     def __init__(self) :
#        super().__init__(self):
#        print('this is the manager class constructer')

# class employee(CEO): #child
#     def __init__(self) :
#     super(). __init__()
#     print('this is employee class  constructer.')

# rahul = employee()
# """


# # hierichal inheritance
# """
# class parent:
#     def greet(self):
#      print("this is parent class")

# class child1(parent):
#   pass

# class child2(parent):
#   pass

# obj = child2()
# obj.greet()

# obj2 = child1()
# obj2.greet()
# """


# """
# class account:
#     def __init__(self,name,balance):
#       self.name = name
#       self.balance = balance

#     def details(self):
#         print(f"hello {self.name} you have {self.balance}")
    

# class saving(account):
#     def __init__(self,name,balance):
#         super().__init__(name,balance)
#         print(f"this is saving calss constructer {self.name}, {self.balance}")


# class current(account):
#     def __init__(self, name,balance,type):
#         super().__init__(name,balance)
#         self.type = type
#         print(f'this is curent class constructor {self.name} , {self.balance} , {self.type}')

# obj = current("mukesh",0, "current")
# """