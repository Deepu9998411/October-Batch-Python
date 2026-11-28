print(max(10,20,30)) 

def add(a,b):
    print(a+b)
add(5,20)   

def square(n):
    print(n*n)
square(5)    


def mshow_day():
    print("Today is Monday")
mshow_day() 


def display(name):
    print("Hello", name)
display("chowdary")



def get_number():
    return 10
num =get_number()
print(num)


def multiply(a,b):
    return 100
num =get_number()
print(num)

def greet(name="chowdary"):
    print(name)
greet()

def student(name,age):
    print(name,age)
student(name="ravi", age=54)

def total(*nums):
    print(sum(nums))
total(10,20,30,40,50)


