#oops->object oriented programming system
'''->A class contains attributes or variables and methods  or functions that can manupulate the data.
   ->A class is the blue print of an object.
   ->An object is an initiation of a class.
   ->Methods are functions defined inside the body of the class.'''
#syntax
'''class classname():
    attribute1
    attribute2
    attribute3...
    ...........
    def functionname(self->(method)):
        statements.......
obj=classname()
obj.functionname()'''


#class declaration
'''class Details():#-class declaration
    name="Harshini"#attribute1
    age=20#attribute2
    city="MTM"#attribute3
    def display(sit):#functionname(method)->method can be any name but we frequently use self.it raises error when we didnot declare method in functionname
        print(sit.name,sit.age,sit.city)#method.attributes
a=Details()#obj=classname()
#print(dir(a))#dir->directory->collection of files
a.display()#obj.functionname()'''


#object instantiation
'''class details():
    def data(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def display(self):
        print(self.name,self.age,self.city)
        #print(name.age,city)#error method.attribute
a=details()
print(dir(a))
a.data("harshini",20,"vijayawada")
a.display()
b=details()
b.data("hasini",17,"Bapatla")
b.display()
a.data("padma",40,"gudlavalleru")
a.display()
a.data("satya",45,"MTM")
a.display()
a.data("vijaya",72,"Bapatla")
a.display()'''




#object initialization
'''class details():
    #creating a constructor
    def __init__(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def display(self):
        print(self.name,self.age,self.city)
a=details("chinnu",20,"MTM")#without constructor it is not possible to pass arguments in a class directly it raises error
a.display()'''



#user input arguments
'''class details():
    def data(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def display(self):
        print(self.name,self.age,self.city)
a=details()
name=input("enter name:")
age=int(input("enter age:"))
city=input("enter city:")
a.data(name,age,city)
a.display()'''


'''class details():
    def data(self):
        self.name=input("enter name:")
        self.age=int(input("enter age:"))
        self.city=input("enter city:")
    def display(self):
        print(self.name,self.age,self.city)
a=details()
a.data()
a.display()'''

'''class details():
    #creating a constructor
    def __init__(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    def display(self):
        print(self.name,self.age,self.city)
a=details(input("name:"),int(input("age:")),input("city:"))
a.display()'''
