#Polymorphism ->(Overriding) same function name but different classes
class mano:
    def hello(self):
        print("hello")
        
class mano1:
    def hello(self):
        print("hi")

a = mano1()
a.hello()
