import re
import numpy as np

path = './input/day_04_demo.txt'

file = open(path)
file_contents = file.read()

horizontal_contents = file_contents.splitlines()
num_XMAS = 0

pattern = re.compile(r'(?=XMAS|SAMX)', flags=re.IGNORECASE)
matches = pattern.findall(file_contents)

horz_XMAS = len(matches)

transposed_contents = [''.join(list(row)) for row in zip(*horizontal_contents)]

matches2 = pattern.findall('\n'.join(transposed_contents))

ver_XMAS = len(matches2)

print(ver_XMAS)

# Making the string into a numpy array and transposing it
# rows = len(horizontal_contents)
# columns = len(horizontal_contents[0])
# xmas_array = np.array([list(i) for i in horizontal_contents])
# print(xmas_array.tostring())