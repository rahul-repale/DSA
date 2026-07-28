from randomize import a

def InsertionSort(l): # O(n**2) time
  for sliceEnd in range(len(l)):
    pos = sliceEnd
    while pos > 0 and l[pos] < l[pos-1]:
      (l[pos], l[pos-1]) = (l[pos-1], l[pos])
      pos = pos - 1
  return l

# it is good for short arrays and sorted arrays
InsertionSort(a)