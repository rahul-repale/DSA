# que 1
# Define a Python function remdup(l) that takes a nonempty list of integers l and removes all duplicates in l, keeping only the last occurrence of each number.

# my ans

# def remdup(l):
#     l.reverse()
#     k = []
#     for i in l:
#         if i not in k:
#             k.append(i)
#     k.reverse()
#     return(k)

# chatgpt ans

# def remdup(l):
#     seen = set()
#     result = []
#     for num in reversed(l):  # Iterate from the right side
#         if num not in seen:
#             seen.add(num)
#             result.append(num)
#     return list(reversed(result))  # Reverse to maintain order

# my new ans

def remdup(l):
    seen = {i for i in l}
    return list(seen)

print(remdup([5,3,1,3,5]))


# que 2
# Write a Python function splitsum(l) that takes a nonempty list of integers and returns a list [pos,neg], where pos is the sum of squares all the positive numbers in l and neg is the sum of cubes of all the negative numbers in l.

def splitsum(l):
    if l == []:
        return False
    pos = 0
    neg = 0
    for i in l:
        if i < 0:
            neg = neg + (i*i*i)
        elif i > 0:
            pos = pos + (i*i)
    return([pos, neg])

# print(splitsum([2,4,6]))


# que 3
# Write a Python function matrixflip(m,d) that takes as input a two dimensional matrix m and a direction d, where d is either 'h' or 'v'. If d == 'h', the function should return the matrix flipped horizontally. If d == 'v', the function should retun the matrix flipped vertically. For any other value of d, the function should return m unchanged. In all cases, the argument m should remain undisturbed by the function.

import copy
def matrixflip(m,d):
    if(m==[]):
        return False
    n = copy.deepcopy(m)
    if d == 'h':
        for i in n:
            i.reverse()
    elif d == 'v':
        n.reverse()
    else:
        return m
    return n

# print(matrixflip([[1, 2], [3, 4]], 'v'))