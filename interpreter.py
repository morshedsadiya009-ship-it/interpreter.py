expression=input("Expression: ")
xx , y , zz = expression.split()

x=int(xx)
z=int(zz)

if y == "+" :
    result = x + z
elif y == "-" :
    result = x - z
elif y == "*" :
    result = x * z
elif y == "/" :
    result = x / z

print(f"{result:.1f}")
