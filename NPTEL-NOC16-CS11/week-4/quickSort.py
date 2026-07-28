from randomize import a
import sys

sys.setrecursionlimit(100000)

# it has one drawback and one strength so its drawback is it takes a lot of time to sort a nearly sorted list in ascending or descending order evan insertion sort does fast sorting for that array so it's worst case is O(n**2) but in the randomise array it is the fastest sorting algorithm this is its strength its average case is O(n log n)
# merge sort takes O(n log n) as worst case time complexity but it also takes O(n) space complexity which makes it so bad for big arrays

def quickSort(a, l, r): 
  if r - l <= 1:
    return()
  
  yellow = l+1
  for green in range(l+1, r):
    if a[green] <= a[l]:
      (a[yellow], a[green]) = (a[green], a[yellow])
      yellow = yellow + 1
  (a[yellow-1], a[l]) = (a[l], a[yellow-1])
  
  quickSort(a, l, yellow-1)
  quickSort(a, yellow, r)
  
# if we only use this it will be slow we'll need one more function which will randomize the array

quickSort(a, 0, len(a))