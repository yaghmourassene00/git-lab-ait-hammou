n = int(input("n = "))

X = []
Z = []
for i in range(n):
    X.append(float(input(f"X[{i}] = ")))

for i in range(n):
    Z.append(float(input(f"Z[{i}] = ")))

A = float(input("A = "))
B = float(input("B = "))
C = float(input("C = "))
D = float(input("D = "))

Y = []
for i in range(n):
    Y.append((A * X[i] + B) / (C * Z[i] + D))

for i in range(n):
    print(f"Y[{i}] = {Y[i]:.4f}")