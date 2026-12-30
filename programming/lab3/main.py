def is_leap_year(year, calendar="gregorian"):
    if calendar == "julian":
        return year % 4 == 0
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def matrix_sum(*matrices):
    rows = len(matrices[0])
    cols = len(matrices[0][0])
    result = [[0] * cols for _ in range(rows)]
    for matrix in matrices:
        for i in range(rows):
            for j in range(cols):
                result[i][j] += matrix[i][j]
    return result

def unique_elements(numbers):
    seen = set()
    result = []
    for x in numbers:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

print(is_leap_year(2024))
print(matrix_sum([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
print(unique_elements([1, 2, 2, 3, 1, 4]))