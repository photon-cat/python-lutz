
# a 4 letter string
S = 'code'

# print S
print(S)

# index 0th item of S
print(S[0])

# the 2nd item at idx 1
print(S[1])

# the last item
print(S[-1])

# negative idxing the normal/hard way using the len
# we can use an arbitrary expression in the square brackets
print(S[len(S) - 1])

# -----SLICING-----

# print a slice of s from 1-2
# X[I:J] X whole column, means give me X starting at offset I up to not including J
print(S[1:3])

# the left bound defaults to 0 and does not have to be specified
print(S[:2])

# everything but the last 0 to 3 
print(S[:-1])

# copying a string, notice the right bound defaults to len
print(S[:])

# -----sequences and concatinations------

# operators like + can mean different things for different objects POLYMORPHISM
# concatinate S and 'xyz'
print(S + 'xyz')

# repeat S 8 times
print(S * 8)

# Immutibility, strings are immutable objects
#S[0] = 'd' 

# you can write expressions that create new objects
S = 'Z' + S[1:]
print(S)

S = 'code'

# type specific methods to strings
# includes find, replace, split, upper, isalpha, rstrip

#using split which splits a string on a delimiter and returns a list of strings
line = 'aa,bbbb,cccc,dd    '
print(line.split(','))

# upper returns a upercased string
print(S.upper())

#isalpha a content test for alphanumeric charactors
print(S.isalpha())

# rstrip removes whitespace
print(line.rstrip())

# you can combine string methods
print(line.rstrip().split(','))

# formatting operations as an expression, string method call, or f-string literal

tool = 'Python'
major = 3
minor = 13

# format expression, uses % operator
version = 'Using %s version %s.%s' % (tool, major, minor)
print(version)
print('software %.2f' % (major))

# format method, uses {} in string and .format method 
version = 'Using {} version {}.{}'.format(tool, major, minor)
print(version)

# fstring literals, string starts with f literal
version = f'Using {tool} {major}.{minor + 1}'
print(version)

# testing example from book
print('{1:,.2f} | {0}'.format('sapp'[1:], 296999.123))
print('{} | {:,.2f}'.format('sapp'[1:], 296999.123))

# simplify just print number with a comma
# example {:,.2f} : means start of formatting rule
# , adds a thousands seperator, 
# .2f rounds the number to 2 dec places and treats as float

# python has a \ escape mechanism
# \n is for newline and \t is for tab, each stands for one character
# in REPL this would be dis

S = 'A\nB\tC'
print(len(S))
print(S)

# in REPL this would be like this
# we can replicate with repr()
# some reason we don't see hex escapes in our current env we get 'A\nB\nC'
# the REPL in the book returned nonprintables as \xNN hex escapes
print(repr(S))

# create multiline strings with triple quotes '''
# each line is concatinated together and newline charactors are added where linebreaks occur (where you press enter

multi = '''
line 1
line 2
line 3\nline 4
'''

# unicode strings
# normal strings are stored as unicode strings
S = 'hack😀'
print(S)

# byte strings are byte based data
# printing a byte string with b
print(b'a\x01c')

# print the hex of 😀
# ord returns the ordinal of that character, the unicode code point
print(hex(ord('😀')))

# print the length of 😀 which is 1 because strings are an array of unicode charactors
print(len('😀'))

# print len of utf-8 encoding of 😀
# enocded bytes will vary
print(len('😀'.encode('utf-8')))