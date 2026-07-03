# que 1
# A positive integer m can be partitioned as primes if it can be written as p + q where p > 0, q > 0 and both p and q are prime numbers.
# Write a Python function primepartition(m) that takes an integer m as input and returns True if m can be partitioned as primes and False otherwise. (If m is not positive, your function should return False.)

def isprime(p):
    if p < 2:
        return False;
    if p == 2:
        return True;
    if p%2 == 0:
        return False;
    for i in range(3,int(p/2)+1, 2):
        if p%i == 0:
            return False;
    return True;

def primepartition(m):
    if m <= 0:
        return False;
    for i in range(0, m//2 +1):
        if isprime(i) and isprime(m - i):
            return True;
    return False;

# print(primepartition(10))


# que 2
# Write a function matched(s) that takes as input a string s and checks if the brackets "(" and ")" in s are matched: that is, every "(" has a matching ")" after it and every ")" has a matching "(" before it. Your function should ignore all other symbols that appear in s. Your function should return True if s has matched brackets and False if it does not.
# Here are some examples to show how your function should work.

def matched(s):
    openCount = 0
    closeCount = 0
    string = list(s)
    for i in string:
        if openCount < closeCount:
            return False
        if i == '(':
            openCount = openCount+1
        elif i == ')':
            closeCount = closeCount+1 
    if openCount == closeCount:
        return True
    else:
        return False
    
# instructor version
def match(s):
    count = 0
    for i in s:
        if i == '(':
            count = count + 1
        elif i == ')':
            count = count - 1
        if count < 0:
            return False
    if count == 0:
        return True
    return False
    
# print(match("((jkl)78(A)&l(8(dd(FJI:),):)?)"))


# que 3
# A list rotation consists of taking the first element and moving it to the end. For instance, if we rotate the list [1,2,3,4,5], we get [2,3,4,5,1]. If we rotate it again, we get [3,4,5,1,2]. 
# Write a Python function rotatelist(l,k) that takes a list l and a positive integer k and returns the list l after k rotations. If k is not positive, your function should return l unchanged. Note that your function should not change l itself, and should return the rotated list

def rotatelist(l,k):
    w = l[0:]
    if (k < 0):
        return l;
    for i in range(1, k+1):
        w.append(w[0]);
        del(w[0]);
    return w

print(rotatelist([1,2,3,4,5],2))