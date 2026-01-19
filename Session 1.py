# Basic Code
print('Hello World')

name = 'Pablo'
age = 20
print(name)
print(age)

#Math Functions
a = 10
b = 4
print(a+b)
print(a-b)
print(a*b)

count = 0
while count < 5:
    print(count)
    count += 1

fruits = ['apple', 'banana', 'cherry']
print(fruits)

print('Pablo said: "Testing Python for the first time."')

#Escapes
print("\"'")

#Can print multiple things using comma separator
print("2+3+4+5=", 2+3+4+5)
print("my age is", 10+10, "and I am", "Italian/Brazilian")
#Comma creates a space between parameters

#Sep replaces the comma in the separator between parameters
print("my age is", 20)
print("my age is", 20, sep="bob")
print(1,2,3,4,5, sep="bob")

#Separator with nothing ("") for full control
print("my age is:", 10+10, ". I am:", "Italian/Brazilian.", sep="")

#end = "", Controls what happens once the print has finished
#end ="\n" is a new line

print("Hello World again")