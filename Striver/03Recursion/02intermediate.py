### find sun of numbers from 1 to N

## parameterized way

def parSum(n, sum):
  if n < 1:
    print(sum)
    return
  parSum(n-1, sum+n)
  
# parSum(3, 0)


## functional way

def fnSum(n):
  if n == 1:
    return 1
  return n + fnSum(n-1)
  
# print(fnSum(8))

# TC -> O(N)
# SC -> O(N) -> because n functions were waiting in stack to get complete


### factorial 

def facto(n):
  if n == 1: return 1
  return n * facto(n-1)

# print(facto(5))

def paramaterizedFacto(n, mul):
  if n == 1: return mul
  return paramaterizedFacto(n-1, mul*n)
  
print(paramaterizedFacto(4, 1))