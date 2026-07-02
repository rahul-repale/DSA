# Method - 1

def gcd(m,n):
    fm = []
    for i in range(1, m+1):
        if(m%i == 0):
            fm.append(i)
    
    fn = []
    for j in range(1, n+1):
        if(n%j == 0):
            fn.append(j)
    
    cf = []
    for f in fm:
        if f in fn:
            cf.append(f)

    return(cf[-1])

print(gcd(73,63))


# method - 2

# def gcd(m, n):
#     cf = []
#     for i in range(1, min(m,n)+1):
#         if (m%i) == 0 and (n%i) == 0:
#             cf.append(i)
#     return(cf[-1])

# print(gcd(54, 36))


# method - 3

# def gcd(m, n):
#     for i in range(1, min(m,n)+1):
#         if (m%i) == 0 and (n%i) == 0:
#             cf = i
#     return(cf)

# print(gcd(51, 34))


#  method - 4

# def gcd(m,n):
#     i = min(m,n)
#     while i > 0:
#         if(m%i) == 0 and (n%i) == 0:
#             return(i)
#         else:
#             i = i-1

# print(gcd(54, 90));