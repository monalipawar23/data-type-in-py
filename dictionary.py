student = {
    "name" : "mona",
    "city": "solapur",
    "collage" : "DYP"
} 
print(student["name"])

print(student["collage"])

print(student["city"])

#print(student["nameee"])#error 
#print(student["nameee"])

#But we can write like this way 

print(student.get("nameee"))
print(student.get("name"))

#add or update 
student["city"] = "kolhapur"
print(student) 

