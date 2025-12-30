tup = (1,5,6 , "ARJUN")
print(type(tup),tup)

#TUPLES ARE IMMUTABLE IN PYTHON 
# CAN CONTAINS MANY DATA TYPES
#WE CAN ALSO DO THE INDEXING SAME AS LIST IN PYTHON
print(tup[-1])

if 5 in tup:
    print("Yes the tuple contains 5")
else:
    print("Does not contain")

#HOW TO CHANGE TUPLE INDIRECTLY
# make a tuple
#convert it into a list
# add changes
# convert vack to tuple

countries = ("Spain", "Italy", "Germany", "France")
print(countries)
temp = list(countries)
temp.append("Russia")
temp.pop(2)

temp[1] = "USA"
countries = tuple(temp)
print(countries)


# find occurences in tuple 

tuple1 = (0,1,2,3,2,3,1,3,2,3)
res = tuple1.count(3)
print(res) #this method will count the number of occurences in a tuple
res = tuple1.index(3) # this method will give the first index of the element in the tuple
print(res)







