import os

path = './input/day01_1.txt'
file = open(path)
file_contents = file.read().split('\n')

a = []
b = []
for entry in file_contents:
    ls = entry.split()
    a.append(int(ls[0]))
    b.append(int(ls[1]))

b = sorted(b)
a = sorted(a)
sum = 0

for index in range(len(a)):
    sum += abs(a[index] - b[index])

# print(sum)

sim_score = 0
for i in a:
    sim_score += i*(b.count(i))

print(sim_score)