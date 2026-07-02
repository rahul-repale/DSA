# in previous lecture we saw some methods to find out gcd of two numbers but those functions were not optimised they will take a lot of time to find out the actual gcd
# so in these lecture we will see some good alternatives which will save our time and space

# Euclid's algorithm with recursion

# lets understand what euclide wanted to state
# euclide stated that if d is gcd of m and n, then it must be m = ad and n = bd
# so if we subtract m & n then we can write it like m - n = ad - bd i.e. m-n = (a-b)d i.e. m-n/d = a-b
# and here a & b are integers that means d is also the gcd of m-n

def gcd(m,n):
    if(m < n):
        (m,n) = (n,m);
    if(m%n) == 0:
        return(n);
    else:
        diff = m-n;
        # recursion :- calls gcd recursively until we get the ans
        return(gcd(n, diff));


# another euclid algo without recursion

def gcd2(m, n):
    if m < n:
        (m, n) = (n, m);
    
    while (m%n) != 0:
        diff = m-n;
        (m,n) = (max(n, diff), min(n, diff));
    
    return(n);


# best way possible - use remainder of the m/n

# In above algorithm we saw to minimize no of steps in loop we reduced the input by substracting m & n but if we give input like (999999999999999999999, 2) it will also take a lot of time to iterate 
# so euclide came up with another equation and it's the best approach to find out the gcd.
# previously what we saw was m-n/d = a-b
# so euclid stated this equation m = qn + r where q is quotient of m/n and r is remainder and it is basic eqn we can fit in any integers in this eqn
# so we can write it like this ad = q*bd + r -> r = ad - qbd -> r = (a-qb)d
# i.e. r/d = a-qb and here a,q & b are integers so we can say that d is also gcd of r
# and if we use this r to find gcd it will take very less no. of steps because r is always going to be minimum than min(m,n)

# method - 1 recursion
def gcd3(m, n):
    if m < n:
        (m,n) = (n,m);
    if (m%n) == 0:
        return n;
    else:
        return(gcd3(n, (m%n)));

# method - 2 => remainder solution => it is fast and efective when parameters are very big
def gcd4(m,n):
    if m < n:
        (m,n) = (n,m);
    while (m%n) != 0:
        (m,n) = (n,(m%n));
    return(n)
print(gcd4(210,90));
