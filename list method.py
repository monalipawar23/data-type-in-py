items = ["Apple","banana","orange"]
print(items)
print(items)
items[1] = "grapes"


#Append 
items.append("Mango")
print(items)

#insert
items.insert(1,"Strawberries")
print(items)

#extend
items.extend(["more banana","pineapples"])
print(items)

#remove
items.remove("Apple")
items.pop(1)

#clear 
items.clear()
print(items)


#Sorting
numbers = [12,32,11,6,5,15,10]
numbers.sort()
print(numbers)

print(11 in numbers)