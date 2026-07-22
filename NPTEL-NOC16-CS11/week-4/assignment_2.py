# que 1
# We have a list of annual rainfall recordings of cities. Each element in the list is of the form (c,r) where c is the city and r is the annual rainfall for a particular year. The list may have multiple entries for the same city, corresponding to rainfall recordings in different years.
# Write a Python function rainaverage(l) that takes as input a list of rainfall recordings and computes the avarage rainfall for each city. The output should be a list of pairs (c,ar) where c is the city and ar is the average rainfall for this city among the recordings in the input list. Note that ar should be of type float. The output should be sorted in dictionary order with respect to the city name.

def rainaverage(l):
    seen = dict()
    repetition = dict()
    for k,v in l:
        if k not in seen:
            seen[k] = float(v)
            repetition[k] = 1
        else:
            seen[k] = seen[k] + float(v)
            repetition[k] = repetition[k] + 1

    outputList = []
    for i in sorted(seen.keys()):
        if i in repetition.keys():
            seen[i] = seen[i]/repetition[i]
        outputList.append((i, seen[i]))

    return outputList

# instructor's solution

# def rainaverage(l):
#   raindata = {}
#   for (c,r) in l:
#     if c in raindata.keys():
#       raindata[c].append(r)
#     else:
#       raindata[c] = [r]
#   outputlist = []
#   for c in sorted(raindata.keys()):
#     thisaverage = sum(raindata[c])/len(raindata[c])
#     outputlist.append((c,thisaverage))
#   return(outputlist)

print(rainaverage([('Bombay',848),('Madras',103),('Bombay',923),('Bangalore',201),('Madras',128)]))


# que 2
# A list in Python can contain nested lists. The degree of nesting need not be uniform. For instance [1,2,[3,4,[5,6]]] is a valid Python list. Write a Python function flatten(l) that takes a nonempty list of lists and returns a simple list of all the elements in the nested lists, flattened out. You can make use of the following function that returns True if its input is of type list.

def listtype(l):
  return(type(l) == type([]))

def flatten(l):
    newlist = []
    for i in l:
        if listtype(i):
            newlist.extend(flatten(i)) # it is same as -> newlist = newlist + flatten(i)
        else:
            newlist.append(i)
    return newlist

print(flatten([1,2,[3],[4,[5,6]]]))