a = "a very long string with emails"
emails = []

f = open("file.txt")
data = f.read()
print(data)
f.close()

#how to write a filee

st = "Hey Arjun you are amazing"
f = open("myfile.txt","w")
f.write(st)
f.close()
f = open("file.txt","r")
lines = f.readlines()  #it will read all the lines in the file and return a list of strings
print(lines)
f.close()

#using while loop
f = open("file.txt","r")
line = f.readlines()
while (line!=""):
    print(line)
    line = f.readline()
f.close()

#using with statement

with open("file.txt","r") as f:
    print(f.read())
    