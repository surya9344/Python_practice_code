# L -> E -> G -> B 
# E -> ENCLOSING
def cart():
    discount= 10
    bill = 45
    def checkout():
        total = bill - (bill*discount/ 100)
        print("Your bill with discount is: ", total)
    checkout()
cart()

# L -> LOCAL VARIABLE
def order():
    food= "pizza"
    print("oder placed, take your order ", food)
    
order()

# G -> Global variable
user_id = "Ram kumar"
def welcome():
     print("welcome ", user_id)
     
def hello():
    print("hello " , user_id)

welcome()
hello()

#  B -> Built-in Variables and Functions
print(__file__)