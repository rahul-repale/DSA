# Assignment 1
# que 1
def f(x):
    d=0
    y=1
    while y <= x:
        d=d+1
        y=y*3
    return(d)

print(f(8538))

# que 2
def h(n):
    s = 0
    for i in range(1,n+1):
        if n%i > 0:
           s = s+1
    return(s)

# print(h(61) - h(60))

# que 3
def g(m,n): 
    res = 0
    while m >= n:
        res = res+1
        m = m-n
    return(res)
print(g(87, 7))

# que 4
def mys(m):
    if m == 1:
        return(1)
    else:
        return(m*mys(m-1))
    

# print(mys(6))