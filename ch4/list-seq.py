# sequences using lists as the example

# lists can have different object types
# here thats int string and float
L = [123, 'text', 1.23]

# we can index and slice lists like strings
print(L[1:])

# list concatination and repeat which make new lists
print(L + [4, 5, 6])
print(L * 2)

# type specific operations to lists
# append
L.append('foo')
print(L)

# pop the 3rd item and print the returned value
print(L.pop(2))
print(L)

# python does not allow indexing out of range
#print(L[3])
# or assignment out of range
#L[3] = 55
#L[44] = 67

# lists can be nested
# this can be used for multidimensional matricies
# here a 3x3 matrix which is a list of 3 lists
M = [[1, 2, 3],
     [4, 5, 6],
     [5, 6, 7]]
print(M)
# print row 2
print(M[1])

# comprehensions
# python allows for list comprehension expressions in []
# collect the items in column 2
# give me row[1] for each row in M as a new list
col2 = [row[1] for row in M]
print(col2)

# update col2 to be 2nd item in M + 1
col2 = [row[1] + 1 for row in M]
print(col2)

# filter col2 to even items
col2 = [row[1] for row in M if row[1] % 2 == 0]
print(col2)

# collecting a diagonal from a matrix
# we want 0 0 1 1 2 2
diag = [M[i][i] for i in [0, 1, 2]]
print(diag)

# repeat the charactors in a string
s = 'hack'
print([i * 2 for i in s])

print(list(range(4)))

