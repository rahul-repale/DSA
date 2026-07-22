def selectionSort(l):
  for start in range(len(l)):
    for i in range(start, len(l)):
      minpos = start
      if l[minpos] > l[i]:
        minpos = i
      (l[start], l[minpos]) = (l[minpos], l[start])
  return l

print(selectionSort([2, 349, 52, 13, 3545, 213, 34, 98, 7, 342, 767]))