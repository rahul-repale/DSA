## print name N times

def printName(i, n):
  if(i > n): return
  print("rahul")
  printName(i+1, n)
  
# printName(1, 4)

# TC -> O(N)
# SC -> O(N) -> because n functions were waiting in stack to get complete


## print 1 to N
 
def oneToN(i, n):
  if i > n: return
  print(i)
  oneToN(i+1, n)
  
# oneToN(1, 4)


## print N to 1
 
def nTo1(n):
  if n < 1: return
  print(n)
  nTo1(n-1)
  
# nTo1(4)


## print 1 to N (backtracking)

def oneToNBack(n):
  if n < 1:
    return
  oneToNBack(n-1)
  print(n)
  
# oneToNBack(4)


## print N to 1 (backtracking)

def nTo1Back(i, n):
  if n < i: return
  nTo1Back(i+1, n)
  print(i)
  
nTo1Back(1, 4)