students = {
    "name" :"nitish",
    "age" :22,
    "city": "Lucknow"
    
}
students["email"] = "nitish@example.com"
students["age"] = 24
print(students);

#get all keys

keys = students.keys()
print(keys)

#get all value

values = students.values();
print(values);

#delete the key 

del students["city"]
print(students)

#check key  if exist
# if "name" in students:
#     print("Name exists!")
    
# if "email" in students:
#     print("Email exists!")
# else:
#     print("Email not found !")        


print("StudentsName :" + students["name"])
print("StudentEmail :" + students["email"] )
print("StudentsAge  :" +  str(students["age"])) 


marks ={
    "Maths": 85,
    "English": 78,
    "Science" : 92,
    "History" : 88
}

total = 0 
for subject in marks :
    print(subject + " :" + str(marks[subject]))
    total = total+marks[subject]
    
    average = total / len(marks)
    print("Average"+ str(average))
    
    contacts = {
    "John": "9876543210",
    "Sarah": "9876543211",
    "Mom": "9876543212"
}

# Search for a contact
name = input("Enter name to search: ")

if name in contacts:
    print(name + "'s number: " + contacts[name])
else:
    print("Contact not found!")