# Expresion solution
# (x + y)x(x+y) == > x^2 + 2xy + y^2
# Let x = 4, y =3

x = int(input("Enter value of x:"))
y = int(input("Enter value of y:"))

#exp = (x + y) * (x+y)
exp = x**2 + 2*x*y + y**2
print("solution: ", exp)
