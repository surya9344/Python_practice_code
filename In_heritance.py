#Single Inheritance
class dad:
    def house(self):
        print("red house")
        
class son(dad):
    def factory(self):
        print("blue factory")

a = son()
a.factory()
a.house()

#Multilevel Inheritance
class grandfather:
    def car(self):
        print("Red car")
class father(grandfather):
    def house(self):
        print("orange house")
class son(father):
    def factory(self):
        print("yellow factory")
        
b = son()
b.factory()
b.house()
b.car()

#Multiple Inheriitance

class grandf():
    def money(self):
        print("money")
class father:
    def bike(self):
        print("black bike")
class mom():
    def restaurant(self):
        print("Good friendly restaurant")
class sons(father,mom,grandf):
    def toys_store(self):
        print("toys Store")
        

c = sons()
c.toys_store()
c.bike()
c.restaurant()
c.money()

#Hierachical Inheritance
class man():
    def property(self):
        print("your property")
class son1(man):
    def flight(self):
        print("your flight expensive")
class son2(man):
    def jet(self):
        print("your jet is new")

harry=son1()
harry.flight()
harry.property()
jon = son2()
jon.jet()
jon.property()

#hybrid Inheritance
class grandpa():
    def more_properties(self):
        print("more properties")
class father(grandpa):
    def business(self):
        print("big business")
class uncle(grandpa):
    def job(self):
        print("good job")   
class son_mika(father):
    def spike(self):
        print("New spike")
        
aaa = son_mika()
aaa.spike() 
aaa.business()
aaa.more_properties()