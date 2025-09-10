a_str = 'Hello World'
print(a_str)    #output will be whole string. Hello World
print(a_str[0])    #output will be first character. H
print(a_str[0:5])    #output will be first five characters. Hello

# Sets - They are mutable and new elements can be added once sets are defined 1
basket ={ 'apple','guava','mango','banana','ornage'}
print(basket)
a= set('abracadabra')
print(a)    #output will be unique characters in the string. {'a', 'b', 'c', 'd', 'r'}
a.add('z');
print(a)

# Frozenset - They are immutable and new elements cannot be added once frozensets are defined
b= frozenset('abracadabra')
print(b)    #output will be unique characters in the string. frozenset({'a', 'b', 'c', 'd', 'r'})
# b.add('z');    #this will give error as frozenset is immutable    it will cuase error
print(b)

#Number Datatypes
int_num = 10    #int datatype  
float_num = 20.5 # float datatype
complex_num = 2 + 3j # complex number datatype 
long_num = 12345678910111121314151617181920  # In Python 3, int can handle long integers

