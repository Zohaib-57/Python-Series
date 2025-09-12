# List in Python

# A list contains items separated by commas and enclosed within square brackets []
# List consists of items of different datatypes
# Properties:
#   -> mutable
#   -> ordered
#   -> index-based

# List Constructor
a = list([1, 2, 3, 'apple', 4, 5])
print(a)  

c = ["Ali", True, 25]
print(c)

# List with repeating elements
a = [2] * 5   # creates [2, 2, 2, 2, 2]
print(a)

# Elements can be accessed using index
print(a[0])   # first element
print(a[-1])  # last element

# List Methods
numbers = [3, 1, 4, 2]

numbers.sort()        # sort the list
print(numbers)

numbers.reverse()     # reverse the list
print(numbers)

numbers.append(5)     # add element at the end
print(numbers)

numbers.insert(2, 10) # insert at index 2
print(numbers)

numbers.pop()         # delete last element
print(numbers)

numbers.remove(10)    # remove element by value
print(numbers)

numbers.clear()       # remove all elements
print(numbers)

letters = ['a', 'b']
letters.extend(['e', 'f', 'g'])   # extend list
print(letters)

# Iteration (using loop)
my_list = ['a', 'b', 'c', 'd']
for item in my_list:
    print(item)

# Nested List
nested_list = [[1, 2, 3], [3, 4, 5], [6, 7, 8]]
print(nested_list)

# List Comprehension
# Creating a list with single line of code
list_comp = [x * x for x in range(1, 6)]
print(list_comp)



# Tuple in Python
# Tuple: An ordered, immutable collection of items.
# Items can be of different datatypes.
# Defined using paranthesis() or tuple()

# Creating Tuples
t = (1, 2, 3, "apple", True)
print(t)

# Accessing elements by index
print(t[0])   # first element
print(t[-1])  # last element

#Accessing the elemetns by slicing
print(t[1:4]) # elements from index 1 to 3

#concatination of tuples
t2 = (4, 5, 6)
t3 = t + t2
print(t3)

#deleting the tuple
del t3
print(t3)  # This will raise an error as t3 is deleted

# Tuple Unpacking with Asterisk (*)
# the " * " operator can be used in tuple unpacking to grab multiple items into a list.
a, b, *c = (1, 2, 3, 4, 5)
print(a)  # 1
print(b)  # 2   
print(c)  # [3, 4, 5]


# Tuple Methods
print(t.count(2))   # count occurrences of 2
print(t.index("apple"))  # find index of "apple"

# Single element tuple must have a comma
single = (5,)
print(single)