# Find the lowest value in an array

array = [7, 12, 9, 11]
minVal = array[0]

for i in array:
    if i < minVal:
        minVal = i

print('Lowest value:',minVal)