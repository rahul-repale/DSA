# que 1
x = ["hair",[23,4],2,"pin",[5]] # Statement 1
y = x[0:8]                      # Statement 2
z = x                           # Statement 3
w = y                           # Statement 4
z[4] = 10                       # Statement 5
y[3] = y[3][0:3] + 'k'          # Statement 6
y[1][1:3] = [5,8]               # Statement 7
w[4][0] = 1000                  # Statement 8
# x[4][0] = 0                   # Statement 9
# a = (x[4][1] == 4)            # Statement 10
# print(x)
# print(z)
# print(y)
# print(w)


# que 2
x = ['super',397,'king',43]
y = x[2:]
u = x
w = y
w = w[0:]
w[1] = 357
x[3:4] = [723]

# print(y[1])
# print(u[3])


# que 3
first = "pterodactyl"
second = ""
for i in range(0, len(first), 2):
  second = second + first[i]

print(second)


# que 4
def mystery(l):
  l[1:3] = l[4:6]
  return()

list1 = [34,69,12,78,23,91,42]
mystery(list1)
print(list1)