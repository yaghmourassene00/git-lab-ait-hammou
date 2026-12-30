N = int(input("N = "))
A = []
for i in range(N):
    A.append(int(input()))

res1 = []
for i in range(N - 1, -1, -2):
    res1.append(A[i])
print(res1)

max_run = 1
cur_run = 1
for i in range(1, N):
    if A[i] == A[i - 1]:
        cur_run += 1
    else:
        if cur_run > max_run:
            max_run = cur_run
        cur_run = 1
if cur_run > max_run:
    max_run = cur_run
print(max_run)

res3 = []
for val in A:
    if val % 2 == 0:
        res3.append(val)
print(len(res3), res3)

L = int(input("L = "))
res4 = []
i = 0
while i < N:
    j = i
    while j < N and A[j] == A[i]:
        j += 1
    if j - i > L:
        res4.append(0)
    else:
        for k in range(i, j):
            res4.append(A[k])
    i = j
print(res4)