from randomize import a

def merge(l, r):
  (c, m, n) = ([], len(l), len(r))
  (i, j) = (0, 0)
  
  while i+j < m+n:
    if i == m:
      c.append(r[j])
      j = j + 1
    elif j == n:
      c.append(l[i])
      i = i + 1
    elif l[i] <= r[j]:
      c.append(l[i])
      i = i + 1
    elif l[i] > r[j]:
      c.append(r[j])
      j = j + 1

  return c

def mergeSort(a, l, r):
  if(r - l <= 1):
    return a[l:r]
  
  mid = (l+r)//2

  left = mergeSort(a, l, mid)
  right = mergeSort(a, mid, r)

  return merge(left, right)

arr = list(range(100000, 0, -1))
mergeSort(a, 0, len(a))