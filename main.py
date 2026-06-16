

# main.py
# #comments  are like  the thing that is commented it can be multi-  lined
# #and can also be single lined
# #for  example : simgle lined


# ##'''VARIALE'''
# # bottle  -> variable
# #pani,oil, juice -> data
#   #sakshi = 100
# #sakshi is the variable, 100 is the data
# #for example we cannnot use "for" because it  is pre-defined by python.
# ##"""numbers"""
# #1. int-> -1,-2,-3,0,5,6,7
# #2. float -> 1.6,3.7,etc...
# #3. complex -> 1+3j, like it also have variable.
# #"""boolean"""
# #they are true false te answer is always in true or false.
# #"""string"""
# # anything you write inside double colne ("")it will be string
# # a = "sakshi" ('s=0,a=1')  [indexing]
# #print(a[1]), print(a[3])
# #print(a[::-1])

# #[start(0):stop(-1):step(1)]

# #'''negative indexing'''  
# #print(a[-3::-1])

# #name = "sakshi"
# #age = 17
# #print("your name is",name,"and your age is",age)
# # second   method
# #print  (f"your name is {name} and your  age  is {age}")
# # third thing
# #name = input("please tell your name")
# #age = input("please tell your  age")
# #print(f"your name is {name} and your age is{age}")
# # the  same thing as up
# #1. operaters
# #2. arithetic operaters (+,-,/,*,//,,**,%)
# #3. logical operaters
# #4. comparistion operaters
# #5.  assigment operaters
# #6.  control flow
# #a = 20
# #b = 5
# #print(a+b)
# #print(a-b)
# #print(a*b)
# #print(a/b)
# # for the 4th one tge aswer will ome in float that is : 4.0
# # the other way
# #print("int(a/b)")
# # this is for getting the answer in integer
# #print(a//b)
# #the next one is for power
# #a = 7
# #b = 2
# #print(a**2)
# # % [mode] used to take out the remeinder
# #print(a%2)

# #BODMAS
# #print((10+20)*2)
# #print(1+20*2)
# #p = float(input("tell your principal amount:"))
# #r = float(input("tell your rate of interest:"))
# #t = float(input("tell your time in years:"))
# #si = (p*r*t)/100

# #print(f"your simple interest will be {si}")


# #for compound interest
# #ci = p*(1+(r/100))**t
# #print(f"your compound interest will be {ci-p}")
# #  comparision operaters
# #(==,>,<,>=,<=,!=)
# # these operaters will compare between two things
# # and they will always produce results in bollean
# #  logical operaters
# # (and, or, not)
#     # AND OPERATER
#        #print ( 12 ==  3 and 56 == 56)
# # all the operaters must be true if a single operation is false the final-
# #result is also going  to be false
#       # OR OPERATER
# # print ( 12>34 or  13==45 or 56==78 or 12==12)
# #IF ANY  ONE OF THE OPERATION IS TRUE THE WHOLE RESULT WILL BE TRUE.
#      # NOT OPERATER'''
# #print(not 12 == 12)
# #  it converts true to false  and false to true
# #  print(not(12==12 and 34==34) and (13 ==  56 or 13!=45))
# # print (bool(0) and 12==12)
#       #CONTROL FLOW
# #(if else,loops(while loop, for loop),functions)

# #age = int(input("tell  your age :- '))
# #if true:
#   #              print("y if statement  is true")

# #'''conditions'''
#   #  age= sam eas above
#   #if age >= 18:
#    #   print("you can vote")

#     #  if   age  <18:
#      #     print("you can not vote i am so sorry")
#  #ELSE IS  A STATEMENT WERE YOU CAN  COMPARE  FOR  EXAPLE CANNNOT WRITE <18
#      #if age >=   18:
#       #   print  ("tou  can vote")
#        #  else:
#         #     print("you cannnot  vote")
#   #    s = "hello how are you"
#    #   print(s[6:9]) 

#     #  print(ord("g"))

# #c = input("give me a charater:-")
# #value = ord(a)
# #if value   >= 65 and the value <= 90
# #print(" its an alphabet")
# #elif value >=97 and the value <=122
# #print("its an alphabet")
# #else:
#   #  print("its not an  alphabet")
#    #for i in range(1,11,1):
#    #print(i)
#    #for y in range(50,151,1):
#    #print(y)
#    #for  h in range(20,31):
#    #print(h)
#    #for j in range(-12,11):
#     #   print(j)
# #for k in range(10,-11,-1):
#  #   print(k)

# #for b in range(5,51,5):
# #print(b)

# #a =  int(input("kon se number ka table chahiye"))
# #for a in range(a,a*10+1,a):
# #for i in range (100):
# #print("hello world")
# ##n = int(input("tell me your stop point :-"))
# ##for i in range(1,n+1):
# ##    print(i)
# ##evensum = 0
# ##oddsum = 0
# ## if i in range(1,n+1):
# ##     if i % 2 == 0:
# ##         evensum = evensum + 1
# ##         else:
# ##             oddsum = oddsum + 1
# ##
# ##print(f"even  sum is {evensum} and odd  sum is  {oddsum}")
# ##
# ##n = int(input("tell  me a number  :-")
# ##
# ##for i  in range(1,n+1):
# ##        if n % i ==  0:
# ##        print(i)
# ##        
# ##   n =  int(input("tell your number  :-"))
# ##        for i in range(1,n+1):
# ##        if n%i == 0:
# ##        print(i)
# ##        
# ## n = int(input("tell me a number:-"))
# ##        for i in range(1,n):
# ##        if n%i == 0:
# ##        print(i)
# ### adding the factors of the given number by the user 
# ##    n = int(input("tell me a number:-"))
# ##        sum = 0
# ##        for i in range(1,n):
# ##        if n%i == 0:
# ##        sum = sum + 1
# ##
# ##if sum == n:
# ##        print("your number is perfect")
# ##else:
# ##    print("not a perfect number")
# ##    
# ##  
# ##  # how do we get to know that its a  prime number
# ##  
# ##n = int(input("enter a number"))
# ##count = 0
# ##
# ##for i  in range (1+n+1):
# ##    if n%i == 0:
# ##        count = count + 1
# ##
# ##if  count  ==  2:
# ##    print("my number  is prime")
# ##    else:
# ##        print("its  an  composite  number")
# ##
# ##
# ##def greeting():
# ##    print("hello good morning")
# ##    
# ##greeting()
# ##greeting()
# ##greeting()
# ##greeting()
# ##
# ##
# ###  parameters and arguments
# ##def palindrom(a,b):
# ##    rev = 0
# ##    copy = n
# ##    while n != 0:
# ##        rev = rev * 10 + n%10
# ##        n = n//10
# ##
# ##        if copy == rev:
# ##            print("palidrome")
# ##            else:
# ##                print("not a palidrome")
# ##                
# ##   palindrom()
# ##   palindrom()
# ##   palindrom()
# ##
# ##   # 1st position  argument
# ##   def multiply(a,b):
# ##       print(a*b)
# ##       multiply(12,67)
# ### 2nd default argument/ keyword arguments
# ##       def info(name,age):
# ##       print(f"your name is {name} and your age is {age}")
# ##       info(12,34,e = 67,c  =  12)
# ##       #if you give  a value using default argument you always
# ##       #  have to give further values using default arguments.
# ##
# ##       #  default  parameters
# ##
# ##       def info(name,age,id  = none):
# ##           print("info recieved")
# ##           info("sakshi,0,126754")
# ##           
# ##       
# ##           
# ##age = int(input("tell your age :-"))
# ##if agechecker(age):
# ##    print("you can vote")
# ##    else:
# ##        print("you cannot vote")
        
# ##def  hello():
# .##    hello2()
# ##    print("hello 1")
# ##    
# ##def hello2():
# ##    hello3()
# ##    print("hello 2")
# ##
# ##def hello3():
# ##    hello4()
# ##    print("hello3")
# ##
# ##def hello4():
# ##    print("hello 4")
# ##
# ##hello1()

# ##
# ##def numbers(n):
# ##    if n == 101:
# ##        return "done"
# ##    print(n)
# ##    numbers(n-1)
# ##numbers(1)

# #list
# ##a=2
# ##b=3
# ##c=7
# ### for creating a list you have   to  use square
# ###  brackets   ([])
# ##l = [2,3,7]
# ### special  powers
# ### 1- hetrogeneous  nature
# ### it can store any  type  of  data types at  once  for example:
# ##l =  [12, "hello",12.67,true,print()]
# ### 2 - ordered.
# ### every  element in list has a designated position.
# ###  3 - mutable   naturals
# ### you can change  anything at any point  of time.
# ### 4 - duplicates
# ### you  can store  duplicate  elements   inside list.
# ##
# ### reading  a  list
# ##a =  [10,20,30,40,50]
# ##print(a)
# ##print(a[4],a[-1])

# # updating a  list
# #a = [10,20,30,40,70]
# #a[-1]
# #print(a)
# #  delete
# # you  can delete a single element and entire list.
# #a  =   [10,20,30,40,50]
# #del   a[-1]
# #print(a)
# # creating loops  on list
# a = [10,20,30,40,]
# # based on values
# for  i   in  a:

# #  here you will access  all the values
# # based on index
# for   i in range(0,len(a)):
#     print(a[i])
# # this loop can access your index aswell
# #  as your  values  and it gives ore  control over your list.
# #  methods
# a  = [1,2,3,4]
# a.append(5)
# print(a)
# l[]
# for i in range(10,20,30,40)
# l.append(i)
# print(l)





# #constructor -->represented by _init_(dunder methods)constructers sabse pehle execute hone wale functions hai doesnt matter inke upar ya neeche koi function present hai.
# class sharmavishnu:
#   def _init_ (self):
#     print("this is constructer function")
     
#      def menu(self):
#       print('paneer kulche')
#       obj = sharmavishnu
#       obj.menu()# main.py
# #comments  are like  the thing that is commented it can be multi-  lined
# #and can also be single lined
# #for  example : simgle lined


# ##'''VARIALE'''
# # bottle  -> variable
# #pani,oil, juice -> data
#   #sakshi = 100
# #sakshi is the variable, 100 is the data
# #for example we cannnot use "for" because it  is pre-defined by python.
# ##"""numbers"""
# #1. int-> -1,-2,-3,0,5,6,7
# #2. float -> 1.6,3.7,etc...
# #3. complex -> 1+3j, like it also have variable.
# #"""boolean"""
# #they are true false te answer is always in true or false.
# #"""string"""
# # anything you write inside double colne ("")it will be string
# # a = "sakshi" ('s=0,a=1')  [indexing]
# #print(a[1]), print(a[3])
# #print(a[::-1])

# #[start(0):stop(-1):step(1)]

# #'''negative indexing'''  
# #print(a[-3::-1])

# #name = "sakshi"
# #age = 17
# #print("your name is",name,"and your age is",age)
# # second   method
# #print  (f"your name is {name} and your  age  is {age}")
# # third thing
# #name = input("please tell your name")
# #age = input("please tell your  age")
# #print(f"your name is {name} and your age is{age}")
# # the  same thing as up
# #1. operaters
# #2. arithetic operaters (+,-,/,*,//,,**,%)
# #3. logical operaters
# #4. comparistion operaters
# #5.  assigment operaters
# #6.  control flow
# #a = 20
# #b = 5
# #print(a+b)
# #print(a-b)
# #print(a*b)
# #print(a/b)
# # for the 4th one tge aswer will ome in float that is : 4.0
# # the other way
# #print("int(a/b)")
# # this is for getting the answer in integer
# #print(a//b)
# #the next one is for power
# #a = 7
# #b = 2
# #print(a**2)
# # % [mode] used to take out the remeinder
# #print(a%2)

# #BODMAS
# #print((10+20)*2)
# #print(1+20*2)
# #p = float(input("tell your principal amount:"))
# #r = float(input("tell your rate of interest:"))
# #t = float(input("tell your time in years:"))
# #si = (p*r*t)/100

# #print(f"your simple interest will be {si}")


# #for compound interest
# #ci = p*(1+(r/100))**t
# #print(f"your compound interest will be {ci-p}")
# #  comparision operaters
# #(==,>,<,>=,<=,!=)
# # these operaters will compare between two things
# # and they will always produce results in bollean
# #  logical operaters
# # (and, or, not)
#     # AND OPERATER
#        #print ( 12 ==  3 and 56 == 56)
# # all the operaters must be true if a single operation is false the final-
# #result is also going  to be false
#       # OR OPERATER
# # print ( 12>34 or  13==45 or 56==78 or 12==12)
# #IF ANY  ONE OF THE OPERATION IS TRUE THE WHOLE RESULT WILL BE TRUE.
#      # NOT OPERATER'''
# #print(not 12 == 12)
# #  it converts true to false  and false to true
# #  print(not(12==12 and 34==34) and (13 ==  56 or 13!=45))
# # print (bool(0) and 12==12)
#       #CONTROL FLOW
# #(if else,loops(while loop, for loop),functions)

# #age = int(input("tell  your age :- '))
# #if true:
#   #              print("y if statement  is true")

# #'''conditions'''
#   #  age= sam eas above
#   #if age >= 18:
#    #   print("you can vote")

#     #  if   age  <18:
#      #     print("you can not vote i am so sorry")
#  #ELSE IS  A STATEMENT WERE YOU CAN  COMPARE  FOR  EXAPLE CANNNOT WRITE <18
#      #if age >=   18:
#       #   print  ("tou  can vote")
#        #  else:
#         #     print("you cannnot  vote")
#   #    s = "hello how are you"
#    #   print(s[6:9]) 

#     #  print(ord("g"))

# #c = input("give me a charater:-")
# #value = ord(a)
# #if value   >= 65 and the value <= 90
# #print(" its an alphabet")
# #elif value >=97 and the value <=122
# #print("its an alphabet")
# #else:
#   #  print("its not an  alphabet")
#    #for i in range(1,11,1):
#    #print(i)
#    #for y in range(50,151,1):
#    #print(y)
#    #for  h in range(20,31):
#    #print(h)
#    #for j in range(-12,11):
#     #   print(j)
# #for k in range(10,-11,-1):
#  #   print(k)

# #for b in range(5,51,5):
# #print(b)

# #a =  int(input("kon se number ka table chahiye"))
# #for a in range(a,a*10+1,a):
# #for i in range (100):
# #print("hello world")
# ##n = int(input("tell me your stop point :-"))
# ##for i in range(1,n+1):
# ##    print(i)
# ##evensum = 0
# ##oddsum = 0
# ## if i in range(1,n+1):
# ##     if i % 2 == 0:
# ##         evensum = evensum + 1
# ##         else:
# ##             oddsum = oddsum + 1
# ##
# ##print(f"even  sum is {evensum} and odd  sum is  {oddsum}")
# ##
# ##n = int(input("tell  me a number  :-")
# ##
# ##for i  in range(1,n+1):
# ##        if n % i ==  0:
# ##        print(i)
# ##        
# ##   n =  int(input("tell your number  :-"))
# ##        for i in range(1,n+1):
# ##        if n%i == 0:
# ##        print(i)
# ##        
# ## n = int(input("tell me a number:-"))
# ##        for i in range(1,n):
# ##        if n%i == 0:
# ##        print(i)
# ### adding the factors of the given number by the user 
# ##    n = int(input("tell me a number:-"))
# ##        sum = 0
# ##        for i in range(1,n):
# ##        if n%i == 0:
# ##        sum = sum + 1
# ##
# ##if sum == n:
# ##        print("your number is perfect")
# ##else:
# ##    print("not a perfect number")
# ##    
# ##  
# ##  # how do we get to know that its a  prime number
# ##  
# ##n = int(input("enter a number"))
# ##count = 0
# ##
# ##for i  in range (1+n+1):
# ##    if n%i == 0:
# ##        count = count + 1
# ##
# ##if  count  ==  2:
# ##    print("my number  is prime")
# ##    else:
# ##        print("its  an  composite  number")
# ##
# ##
# ##def greeting():
# ##    print("hello good morning")
# ##    
# ##greeting()
# ##greeting()
# ##greeting()
# ##greeting()
# ##
# ##
# ###  parameters and arguments
# ##def palindrom(a,b):
# ##    rev = 0
# ##    copy = n
# ##    while n != 0:
# ##        rev = rev * 10 + n%10
# ##        n = n//10
# ##
# ##        if copy == rev:
# ##            print("palidrome")
# ##            else:
# ##                print("not a palidrome")
# ##                
# ##   palindrom()
# ##   palindrom()
# ##   palindrom()
# ##
# ##   # 1st position  argument
# ##   def multiply(a,b):
# ##       print(a*b)
# ##       multiply(12,67)
# ### 2nd default argument/ keyword arguments
# ##       def info(name,age):
# ##       print(f"your name is {name} and your age is {age}")
# ##       info(12,34,e = 67,c  =  12)
# ##       #if you give  a value using default argument you always
# ##       #  have to give further values using default arguments.
# ##
# ##       #  default  parameters
# ##
# ##       def info(name,age,id  = none):
# ##           print("info recieved")
# ##           info("sakshi,0,126754")
# ##           
# ##       
# ##           
# ##age = int(input("tell your age :-"))
# ##if agechecker(age):
# ##    print("you can vote")
# ##    else:
# ##        print("you cannot vote")
        
# ##def  hello():
# .##    hello2()
# ##    print("hello 1")
# ##    
# ##def hello2():
# ##    hello3()
# ##    print("hello 2")
# ##
# ##def hello3():
# ##    hello4()
# ##    print("hello3")
# ##
# ##def hello4():
# ##    print("hello 4")
# ##
# ##hello1()

# ##
# ##def numbers(n):
# ##    if n == 101:
# ##        return "done"
# ##    print(n)
# ##    numbers(n-1)
# ##numbers(1)

# #list
# ##a=2
# ##b=3
# ##c=7
# ### for creating a list you have   to  use square
# ###  brackets   ([])
# ##l = [2,3,7]
# ### special  powers
# ### 1- hetrogeneous  nature
# ### it can store any  type  of  data types at  once  for example:
# ##l =  [12, "hello",12.67,true,print()]
# ### 2 - ordered.
# ### every  element in list has a designated position.
# ###  3 - mutable   naturals
# ### you can change  anything at any point  of time.
# ### 4 - duplicates
# ### you  can store  duplicate  elements   inside list.
# ##
# ### reading  a  list
# ##a =  [10,20,30,40,50]
# ##print(a)
# ##print(a[4],a[-1])

# # updating a  list
# #a = [10,20,30,40,70]
# #a[-1]
# #print(a)
# #  delete
# # you  can delete a single element and entire list.
# #a  =   [10,20,30,40,50]
# #del   a[-1]
# #print(a)
# # creating loops  on list
# a = [10,20,30,40,]
# # based on values
# for  i   in  a:

# #  here you will access  all the values
# # based on index
# for   i in range(0,len(a)):
#     print(a[i])
# # this loop can access your index aswell
# #  as your  values  and it gives ore  control over your list.
# #  methods
# a  = [1,2,3,4]
# a.append(5)
# print(a)
# l[]
# for i in range(10,20,30,40)
# l.append(i)
# print(l)





# #constructor -->represented by _init_(dunder methods)constructers sabse pehle execute hone wale functions hai doesnt matter inke upar ya neeche koi function present hai.
# class sharmavishnu:
#   def _init_ (self):
#     print("this is constructer function")
     
#      def menu(self):
#       print('paneer kulche')
#       obj = sharmavishnu
#       obj.menu()