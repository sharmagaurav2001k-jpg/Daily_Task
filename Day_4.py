'''1. No Arguments, No Return

Question 1 : Ek function banao jiska naam welcome() ho, Function ke andar "Welcome to Python" print karo, Function ko call karo.

def welcome():
    print("Welcome to Python")

welcome()

Question 2: Ek function banao jiska naam student() ho, Student ka naam print karo, Student ki age print karo,
Student ka course print karo.

def student():
    print("Name: Gaurav sharma")
    print("Age : 24 year")
    print("Course: Data Analytics")

Question 3: Ek function banao jiska naam calculator() ho, 20 aur 10 ka addition print karo, 50 aur 20 ka subtraction print karo,5 aur 4 ka multiplication print karo.

def calculator():
    print("Addition:",20+10)
    print("substraction:",20-10)
    print("Multiplication:",20*10)
    print("devison:",20/10)

Topic 2 : Arguments, No Return

Question 1: Ek function add(a, b) banao aur 50 aur 20 ka addition print karo.

def mark (a,b):
    print(a+b)

mark(50,20)

Question 2: Ek function student(name, age) banao.Name print karo.Age print karo.

def student(Name, Age):
        print("your Name is",Name)
        print("your age is",Age)

student("Grv",24)

Question 3: Ek function calculator(a, b) banao.Conditions: Addition karo, Subtraction karo. Multiplication karo.

def calculator(a,b):
      print("addition:",a+b)
      print("Substraction:",a-b)
      print("Multiplication:",a*b)
      print("Divison:",a/b)

calculator(10,2)


Topic 3: No Arguments, With Return Function


Question 1 :Ek function add() banao. a = 50, b = 20, Addition ko return karo.

def add():
    a = 50
    b = 20
    return(a+b)

jod = add()
print(jod)


Question 2:Ek function marks() banao, English = 80, Math = 90, Science = 85, Total marks return karo.

def marks():
    english = 80
    math = 90
    science = 85
    return (english+math+science)

total = marks()
print(total)

Question 3: Simple Calculator, Ek function calculator() banao, a = 20, b = 10, 
Addition calculate karo, Result return karo.'''

def calculator():
    a = 20
    b = 10
    return(a+b)

add = calculator()
print(add)



















