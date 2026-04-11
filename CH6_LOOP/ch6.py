# for i in range(5):
#     print("Number :" + str(i))

# for i  in  range( 1 , 8 ) : print(i)


# for i in range(0 , 11 , 3): print(i);


# count = 10 ;
# while count > 0 : print(count) ; count  = count - 1;

# total = 0 
# for i in range ( 1 , 6) : total =  total + i ;print("Adding " ,str(i),"Total : "+str(total))

# name = input("Enter a Name ")
# for i in  range (10) : print(name);
number = int(input("Enter a number: "))

if number <= 1:
    print("Not Prime")
else:
    for i in range(2, number):
        if number % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")