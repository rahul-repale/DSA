# digit extraction

# 7789 % 10 = 9 and 7789 // 10 = 778
# 778 % 10 = 8 and 778 // 10 = 77

# reverse num => revNum * 10 + last digit

# armstrong num => 371 == 3**3 + 7**3 + 1**3

n = 3678786

import math
# print(math.sqrt(n))

#  gcd (euclidean algo) =>


def gcd(n, m):
  if n == 0: return m
  elif m == 0: return n
  if n > m: n = n % m 
  else: m = m % n
  return gcd(n, m)

# print(gcd(38901234896000, 72342342324234234234))


