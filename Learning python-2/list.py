l = [3,5,6,4,7,8,9,12,11]
print(l)
print(type[l])
print(l[0])

#LIST ARE MUTABLE IN PYTHON MEANS THAT THEY CAN BE CHANGABLE
# a list can have different data types
#if a list is given through negative index , do this method of len function 
print(l[-3])
print(len(l)-3)
print(l[5-3])
print(l[2])

if 7 in l:
    print("7 is in the list")
else:
    print("7 is not in the list")
# same thing applies for the strings as well
if "Ar" in l:
    print("Yes")
else:
    print("No")

print(l[0:3:2])

a = [i*i for i in range(20)]
print(a)

#SOME COMMON LIST METHODSS IN PYTHON 
b = [1,2,3,20,56,73]
print(b)
b.append(4) 
b.sort(reverse=True) # MAKE THE LIST IN REVERSE ORDER 
print(b)
b.reverse()
print(b)

m = [300,500,700]
b.extend(m)
print(b)

k = m + b
print(k)