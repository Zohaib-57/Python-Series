# Set in Python

# Set: An unordered collection of unique elements.
# Defined using {} or set()

s = {1, 2, 3, 3, 4, 5}  # duplicates auto-removed
print(s)

#creating sets in different ways
# Using curly braces {}
set1 = {1, 2, 3, 4}
print(set1)

# Using set() constructor
set1 = set()
print(set1)

# From string → creates set of unique characters
set1 = set("GeeksForGeeks")
print(set1)

# From list
set1 = set(["Geeks", "For", "Geeks"])
print(set1)

# From tuple
tup = ("Geeks", "for", "Geeks")
print(set(tup))

# From dictionary (keys only)
d = {"Geeks": 1, "for": 2, "Geeks": 3}
print(set(d))


# Methods
s.add(6)             # add element
print(s)

s.update([7, 8])     # add multiple elements
print(s)

s.remove(2)          # remove element (error if not present)
print(s)

s.discard(10)        # remove element (no error if not present)
print(s)

popped = s.pop()     # remove random element
print(popped, s)

s.clear()            # empty set
print(s)

# Set operations
A = {1, 2, 3}
B = {3, 4, 5}

print(A.union(B))         # {1,2,3,4,5}
print(A.intersection(B))  # {3}
print(A.difference(B))    # {1,2}
print(A.symmetric_difference(B))  # {1,2,4,5}


# Dictionary in Python

# Dictionary: Collection of key-value pairs
# Keys are unique and immutable, values can be any type.
# Defined using {} or dict()

student = {
    "name": "Ali",
    "age": 21,
    "course": "CS"
}
print(student)

# Accessing values
print(student["name"])         # Ali
print(student.get("age"))      # 21

# Adding/Updating
student["grade"] = "A"
student["age"] = 22
print(student)

# Removing
student.pop("course")          # remove by key
print(student)

student.popitem()              # remove last item
print(student)

del student["name"]            # delete specific key
print(student)

student.clear()                # remove all items
print(student)

# Dictionary Methods
person = {"a": 1, "b": 2, "c": 3}
print(person.keys())      # dict_keys(['a','b','c'])
print(person.values())    # dict_values([1,2,3])
print(person.items())     # dict_items([('a',1),('b',2),('c',3)])

# Iterating through dictionary
for key, value in person.items():
    print(key, value)

# Dictionary comprehension
squares = {x: x*x for x in range(1, 6)}
print(squares)