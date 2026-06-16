
##list.
###  0,1,2,3,4.
##1  =  [1,2,3,4,5,6]
##1[3] = 20
##print(1)
##
###slicing
##start_index:s_index:step_skip
##step(by_default = +1)
##
##
###  0,1,2,3,4
##1 = [1,2,3,4,5]
##print(1[1:4:])
##itarting  on loop
##1. direct loop - iteams are printed
##2. index loop - the values  of the index are printed
## # direct loop
## 1 = [1,2,3,4,5]
## for i in 1:
##     print(i)
### index loop.
##for i in range(len(1)):
##    print(i,l[i])# index, values..
##
##'''
##methods in list.
##1. append()
##2.extend()
##3. insert()
##4. pop()
##5. remove()
##6. clear()
##'''
##    
##l = [1,2,3,4,5,6]
##11 = [6,7,8]
### print(l+11)
##l.extend(11)
##print(l)
##
##
##l = [1,2,3,4,5]
##l.pop(2)
##print(1)
##
##''' l.remove(s)
##print(l)'''
##
##l = [1,2,3,4,5,6]
##l.clear
##print(l)
##
##
###remove a list by k elments.
##l = [10,20,30,40]
##k = 2
##for i in range(k)
##last = l[len(l)-1]
##for j in range(len(l)-1,0,-1):
##    l[j] = j[j-1]
##    l[0] = last
##
##    print(l)
##
##
### function
##
##'def(define)'
##def greet(gender:str):#parameter
##    print(f"hello,{gender}")
##    
##greet()
##
##def rotate_elements(l,k)
##for i in range(k):
##    last = l[len(l)-1]
##
##    for j in range(len(l)-1,0,-1):
##        l[j] = l[j-1]
##        1[0] = last
##        return 1
##
##
##
##
##
##
###sets
####1. unordered  (no intexting)
####2. semi-  mutable (can add,but cannot change  or remove)
####3. unique elements (no duplicates)
####4. hetrogrnrous(can contain  different data  types)
##
#### s = set()
####s= {1,2,3,4}
####print(type(s))
##''' #methods in sets
##1. add()# for  adding single element/values.
##s = {1,2,3,4,5}
##s.add(6)
##2. update()# for adding multiple eleents/values.
##s.update([7,8,9])
##print(s)
##3. remove() # if  value is not present we will get a error.
##s.remove()
##4.discard() # if the value is not present we  will not get a error.
##s.discard()
##5. pop()# removes first element  from the set.
##s.pop()
##6.clear()# removes all the elements/values from the set.
##s.clear()
##'''
##
##'''
##1. intersection
##2.union
##3.difference
##4.symmetric difference
##'''
##s1 = {1,2,3,4}
##s2 = {2,3,4,6}
##print(f"intersection:{s1.intersection(s2)}")
##print(f"union:{s1.union(s2)}")
##print(f"difference s1:{s1.difference(s2)}")
##print(f"symmetric  difference:{s1.symmetric_difference(s2)}")
##
##
########## TUPLES ########
##'''
##1.tuples are ordered (indexing)
##2.can have  duplicity.
##3.are hetrogeneous.
##4.are immutable.
##'''
##'''t = ()# empty  tuples.
##t = (,2,,3,4,5)
##
##for i  in t:
##    print(i)
##
##for i in range(len(t)):
##    print(i,t[i])
##
##index  loop
##for i in range(len(t)):
##    print(i,t[i])
##    
##for index,value in enumerates(t):
##    print(index,value)'''
##
####t = (1,2,3,4,5)
####print(t[2])
####print(t[1:4])
##
##'''methods in tuples'''
##1. count()
##2. index()
##
##t = (1,2,2,2,2,3,3,3,4,4,5)
##print(t.count(2))
##print(t.count(3))
##
##print(t.index(1))
##print(t.index(2)) #first occurance of 2
##
##t = (1,2,3,2,2,4,4,5)
##print(3 in  t)  # membership operater
##print(9 in t)
#####tuple packing/unpacking
##
##t = (1,2,3,4,5)
##a,b,c,d,e = t # this is unpacking.
##print(a)
##print(b)
##print(c)
##print(d)
##print(e)
##
##a = 1,2,3 # this is packing.
##
#### star expression (*) ##
##t = (1,2,3,4,5)
##a,*b,c = t
##print(a)
##print(b)   # middle value extraction.
##print(c)
##
## #merge  two tuples.
##t1 = (1,2,3)
##t2 = (4,5,6)
##print(t1+t2)
##
###  file handling.
##modes
##----------
##'''                2. agar purani file hai  to ewrite ho jaegi.)
##a = append ode.
##e - readd mode.
##x - create  mode.'''
##
##
##'''file  = opean('gangadhar.txt','r')
##for   i  in file:
##print(i)
##file.close()'''
##
### with  statement(auto close)
## 'with open('gangdhar.txt','r') as file:''
## print(file.read())
##
## with open('gangadhar.txt','w') as file:
##     file.write('content overwritten')
##     print('done')
##
##
### paths
###   
##'''
##from  pathlib import path
##p =  path('shaktiman.txt')
##if p.exists():
##  print('file exists')
##else:
##  print('file dont exist')'''
##           
### project - CRUD operaters.
##
##from pathlib import path
##def readfileandfolder():
##    p = path
##    items = list(p.rglob('*'))
##    for index, file in
##    enumerate(iteams):
##        print(f'{index+1}-{file}')
##
##
##def create_file():
##    readfileandfolder()
##  # c:\users\user\Appdata\local\program\python\python314\list.py
##  file_name = input('enter name of your file:')
##  p = path(file_name)
##  if p.exists():
##      print('FILE ALREADY EXISTS')
##    else:
##        with open(file_name,'w')as
## file:
##     content = input('enter your file content:')
##     file.write(content)
##     print('FILE ADDED')
##
##     def read_file():
##         readfileandfolder()
##         file_name = input('enter name  of your file:')
##          p = path(file_na,e)
##          if p.exists():
##              with open(file_name,'r')as
##              file:
##                  print(file.read())
##                  else:
##                      print('FILE NOT FOUND.')