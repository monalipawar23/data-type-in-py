student = {
    "name" : "mona",
    "city": "solapur",
    "collage" : "DYP"
}  

student.pop("name")
print(student)
#delete
student["class"] = "12th"
print(student)
student.popitem()
print(student) 

#keys print 
print(student.keys())
print(student)


#values
print(student.values())

#items 
print(student.items())

#clear method 
student.clear()
print(student)


