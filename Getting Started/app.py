import keyword

print("Hello world")

#integer
a=67
print(a)

#floating-point
pi=3.14
print(pi)

#character
c ='A'
print(c)

#String
name ="zohaib"
print(name)

#boolean
q = True
print(q)

#null or empty
x =None
print(x)

#python keyword                        
print(keyword.kwlist) #these keywords cannot be used to assign a varibale

# Rules for variable naming:
#         1.Variables names must start with a letter or an underscore.InterruptedErrorx  = True   # valid
#  _y = True   # valid
#  9x = False  # starts with numeral
#  => SyntaxError: invalid syntax  
#  $y = False #  starts with symbol
#  => SyntaxError: invalid syntax

#         2.The remainder of your variable name may consist of letters, numbers and underscores.
#  has_0_in_it = "Still Valid"

#         3.Names are case sensitive.
#  x = 9  
# y = X*5  
# =>NameError: name 'X' is not defined

# There is no need to specify the datatypes in python program ,the interpreter automatically picks the suitable datatypes for the variable assigned.\

a = 2
print(type(a))
 # Output: <type 'int'>

b = 9223372036854775807
print(type(b))
 # Output: <type 'int'>

pi = 3.14
print(type(pi))
 # Output: <type 'float'>

c = 'A'
print(type(c))
 # Output: <type 'str'>

name = 'John Doe'
print(type(name))
 # Output: <type 'str'>

q = True
print(type(q))
# Output: <type 'bool'>

x =None
print(type(x))
#Output: <type 'NoneType'>

#can assing multiple value to multiple variables in one line.
# name_1,name_2,name_3 = "Ali","Hassan","Zubiar"
# print(name_1,name_2,name_3)
#  #the number of varibales assinged must be equal to the values provided
# a,b,c = 2,3
# print(a,b,c) # the third value is missing

# a,b = 1,2,4 #the third value assingment is missing
# print(a,b)

# a,b,_ = 1,2,8
# print(a,b,_)

# Assinging the single value to multiple varibales
# e = f = g = 2
# print(e,f,g)

# use of cascading assingment
# a=b=c=89
# print(a,b,c)
# b=90
# print(a,b,c)

# cascading assignmnet incase of object
# the assignment change is reflected in both the objects

x = y = ['ali','khan','zubi']
print(x,y)
x[0] = 'hassan'
print(y)
print(x)
print(y,x)


# Examples of immutable Data Types:
#  int, 
# long, 
# float, 
# complex
#  str
#  bytes
#  tuple
#  frozenset

#  Examples of mutable Data Types:
#  bytearray
#  list
#  set
#  dict