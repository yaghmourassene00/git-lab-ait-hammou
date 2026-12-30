rows = 3
cols = 10

A = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(float(input(f"A[{i}][{j}] = ")))
    A.append(row)

limit1 = float(input("limit1 = "))
limit2 = float(input("limit2 = "))

count = 0
for i in range(rows):
    row_sum = 0
    for j in range(cols):
        row_sum += A[i][j]

    if row_sum > limit1 and row_sum <= limit2:
        print(f"row {i}")
        count += 1

print(count)