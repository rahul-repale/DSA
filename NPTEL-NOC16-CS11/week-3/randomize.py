import random

def randomize(a):
  for i in range(len(a)//2):
    j = random.randrange(0, len(a), 1)
    k = random.randrange(0, len(a), 1)
    (a[j], a[k]) = (a[k], a[j])
   
   
a = list(range(100000, 0, -1))
randomize(a)
