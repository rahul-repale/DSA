# Exception Handling

try:
    a = 10
    print(a/0)
except ZeroDivisionError:
    print('Error')
except:
    print('error')
else:
    print('done')
    

# file handling
f = open('./Week_5/a.txt', 'r')
print(f.readline(), end='')
print(f.read()) # after readline our cursor goes to newline
f.seek(0) # moves cursor position to starting position again
print(f.read())
f.close()
h = open('./Week_5/a.txt', 'w')
print(h.write('hey I am Rohan'))


# string functions
# .split(''), ','.join(listName), .strip()