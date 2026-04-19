for i in range(0,8,2) :
    print(i)

my_list = ["yash","jaish",25,"software developer",True]
for i in my_list :
    print(i)   

my_list[0]="shreya"
print(my_list)
    
my_dict = {
    "name":"yash",
    "age":25,
    "profession":"software developer"
    }

for key in my_dict :    
    print(key + " : " + str(my_dict[key]))
    type_of_value = type(my_dict[key])
    print("Type of value: " + str(type_of_value))
    
def cal(age):
    
    if(age<18):
        print("You are a minor.")
    else:
        print("You are an adult.") 
cal(26) 

def greet(name):
    print(f"Hello, {name}!")
greet("Yash")

def greeti(last_name,first_name="John"):
    print(f"Hello, {first_name} {last_name}!")
greeti("Yash", "Kumar")

def name():
    firsname=input("Enter your first name: ")
    lastname=input("Enter your last name: ")
    return firsname,lastname   

first_name,last_name = name()
print(f"Hello, {first_name} {last_name}!")

try:
    result = 10 / 0
    print ("Result: " + str(result))
except :
    print("Error: Division by zero is not allowed.")