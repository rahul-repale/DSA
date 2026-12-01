# rules
# 1. outer loop = rows
# 2. Inner loop = columns, connect them somehow to rows
# 3. Print anything inside inner loop
# 4. Observe the symmetry

m = int(input("give num: "))


# 1. * * * *
#    * * * *
#    * * * *
#    * * * *

def pattern1(n):  
  for i in range(n):
    for j in range(n):
      print("*", end=' ')
    print("")
      
# pattern1(m)


# 2.  *
#     * *
#     * * *
#     * * * *

def pattern2(n: int):
  for i in range(n):
    for j in range(i+1):
      print("*", end=' ')
    print('')
       
# pattern2(m)


# 3. 1
#    1 2 
#    1 2 3
#    1 2 3 4

def pattern3(n: int):
  for i in range(n):
    for j in range(i+1):
      print(j+1, end=" ")
    print("")
    
# pattern3(m)


# 4. 1
#    2 2 
#    3 3 3
#    4 4 4 4

def pattern4(n: int):
  for i in range(n):
    for j in range(i+1):
      print(i+1, end=" ")
    print("")

# pattern4(m)


# 5. * * * *
#    * * *
#    * *
#    *

def pattern5(n: int):
  for i in range(n, 0, -1):
    for j in range(i):
      print('*', end=' ')
    print('') 

# pattern5(m)


# 6. 1 2 3 4 
#    1 2 3 
#    1 2 
#    1 

def pattern6(n: int):
  for i in range(n):
    for j in range(n-i):
      print(j+1, end=' ')
    print('')

# pattern6(m)


# 7.      *
#       * * *
#     * * * * *
#   * * * * * * *

def pattern7(n: int):
  for i in range(n):
    print(((n-1-i)*2)*" ", end='')
    for j in range((2*i)+1):
      print('*', end=' ')
    print((((n-1-i)*2)-1)*" ", end='')

# pattern7(m)


# 8. * * * * * * *
#      * * * * *
#        * * *
#          *

def pattern8(n):
  for i in range(n):
    for j in range(2*i):
      print(' ', end='')
    for j in range((2*(n-i))-1):
      print('*', end=' ')
    for j in range((2*i)-1):
      print(' ', end='')
    print('')

# pattern8(m)


# 9. * 
#    * * 
#    * * * 
#    * * * *
#    * * *
#    * *
#    *

def pattern9(n):
  for i in range(1, 2*n, 1):
    stars = i
    if i > n:
      stars = (2*n)-i
    for j in range(stars):
      print('*', end=' ')
    print('')
      
# pattern9(m)


# 10. 1
#     0 1
#     1 0 1
#     0 1 0 1


def pattern10(n: int):
  start = 1
  for i in range(n):
    if i%2==0: start=1
    else: start=0
    for j in range(i+1):
      print(start, end=' ')
      start = 1 - start
    print('')
    
# pattern10(m)


# 11. 1      1
#     12    21
#     123  321
#     12344321

def pattern11(n):
  for i in range(1, n+1):
    for j in range(1, i+1):
      print(j, end='')
    for j in range(n-i):
      print(' ', end=' ')
    for j in range(i, 0, -1):
      print(j, end='')
    print('')
    
# pattern11(m)


#  12. 1
#      2 3
#      4 5 6
#      7 8 9 10

def pattern12(n):
  counter = 1
  for i in range(n):
    for j in range(i+1):
      print(counter, end=' ')
      counter += 1
    print('')
    
# pattern12(m)


# 13. A
#     A B
#     A B C
#     A B C D

def pattern13(n: int):
  for i in range(1, n+1):
    for j in range(65, 65+i):
      print(chr(j), end=' ')
    print('')

# pattern13(m)


# 14.    A
#      A B A
#    A B C B A
#  A B C D C B A

def pattern14(n):
  for i in range(n):
    for j in range(n-(i+1)):
      print(' ', end=' ')
    ch = 64
    for j in range(2*i+1):
      if j < (2*i+1)/2: ch+=1
      else: ch-=1
      print(chr(ch), end=' ')
    for j in range(n-(i+1)):
      print(' ', end=' ')
    print('')

# pattern14(m)


# 15. D
#     C D
#     B C D
#     A B C D

def pattern15(n):
  for i in range(n):
    for j in range(i+1):
      print(chr(64+n-i+j), end=' ')
    print('')

# pattern15(m)


# 16. 4 4 4 4 4 4 4
#     4 3 3 3 3 3 4
#     4 3 2 2 2 3 4
#     4 3 2 1 2 3 4
#     4 3 2 2 2 3 4
#     4 3 3 3 3 3 4
#     4 4 4 4 4 4 4

def pattern16(n: int):
  for i in range(2*n-1):
    for j in range(2*n-1):
      top = i
      left = j
      bottom = 2*n - 2 - i
      right = 2*n - 2 - j
      print(n-min(top, left, bottom, right), end=' ')
    print('')

pattern16(m)