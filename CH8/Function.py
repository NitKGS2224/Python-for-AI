def hello(name):
    print("Hello i am "+ name)
    print("today i complete function topic")
    
hello("Nitish")

def college(BBD):
    print("Hello Which college"+ "is?"+BBD)
    print("Location")
    
college("BaBu Banarasi Das")


def calculate_area(length , width):
    area = length * width
    return area

room_area = calculate_area(8 , 9)
print("Room Area :" + str(room_area))


def is_even(number):
    if number % 2 == 0:
        return True;
    else:
        return False
    
result1 = is_even(4)
print(result1)

result2 = is_even(23)
print(result2)

def isOdd(num):
    if num %2 != 0:
        return True;
    else:
        return False;
    
result3 = isOdd(7) 
print( result3)

def say_hello(name , age):
    print("Hello",name)
    print("you are ", age," years old!" )
    
say_hello("Nitish", 90)

def max_number(a, b):
  
    if a >= b : return a 
    else: return b
result = max_number(15, 23)
print(result)  