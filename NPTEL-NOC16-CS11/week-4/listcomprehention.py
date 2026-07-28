a = [(x,y,z) for x in range(1, 100) for y in range(x, 100) for z in range(y, 100) if x**2 + y**2 == z**2]

print(a)