import re
import numpy as np

path = './input/day_04.txt'

file = open(path)
file_contents = file.read()
num_XMAS = 0

horizontal_contents = file_contents.splitlines()

pattern = re.compile(r'(?=XMAS|SAMX)', flags=re.IGNORECASE)

matches = pattern.findall(file_contents)
horz_XMAS = len(matches)

transposed_contents = [''.join(list(row)) for row in zip(*horizontal_contents)]

matches2 = pattern.findall('\n'.join(transposed_contents))
ver_XMAS = len(matches2)



#Making the string into a numpy array and transposing it
rows = len(horizontal_contents)
columns = len(horizontal_contents[0])
xmas_array = np.array([list(i) for i in horizontal_contents])

count = 0
for i in range(rows):
    for j in range(columns):
        diag = ''
        diag2 = ''
        for k in range(4):
            index1 = i+k
            index2 = j+k

            if i+k > rows-1 or j+k >columns-1:
                break
            else:
                diag += xmas_array[i+k][j+k]

        for l in [0, -1, -2, -3]:
            index1 = i-l
            index2 = j+l

            if index1 > rows - 1 or index2 < 0:
                break
            else:
                diag2 += xmas_array[index1][index2]

        if diag == 'XMAS' or diag == 'SAMX':
            count +=1

        if diag2 == 'XMAS' or diag2 == 'SAMX':
            count +=1

count2 = 0 
for i in range(rows):
    for j in range(columns):
        diag = ''
        for k in range(3):

            if i+k > rows-1 or j+k > columns-1:
                break
            else:
                diag += xmas_array[i+k][j+k]
        
        if diag in ['MAS', 'SAM']:
            diag2 = ''
            for k in range(3):
                if i+k > rows-1 or j-k+2 < 0:
                    break
                else:
                    diag2 += xmas_array[i+k][j-k+2]

            if diag2 in ['MAS', 'SAM']:
                count2 +=1

print(count2)