def create_2d_arr(x, y):
    return [[0]*y for i in range(x)]  # tworzy listę x wierszy, każdy z y zerami

array = create_2d_arr(3, 5)

for row in array:
    print(row)