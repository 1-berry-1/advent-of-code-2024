path = './input/day_03.txt'
file = open(path)

file_contents = file.read()
substring = 'mul('
num_list= []
do = True

while file_contents.find(substring) != -1:
    pos = file_contents.find(substring)
    final_substring = file_contents[pos+4:]

    if file_contents[0:pos].find('don\'t()') != -1:
        do = False

    if file_contents[0:pos].find('do()') != -1 and do==False:
        do = True
    
    file_contents = file_contents[pos+4:]

    num = ''
    dummy_list = []

    for i, st in enumerate(final_substring):
        if st.isdigit() == False and st != ',' and st != ')':
            dummy_list = []
            break

        if st.isdigit():
            num += st
        elif st == ',':
            dummy_list.append(num)
            num = ''
        elif st == ')':
            dummy_list.append(num)
            file_contents = file_contents[i+1:]
            break
    
    if len(dummy_list) == 2 and do:
        mul = 1
        for i in dummy_list:
            mul *= int(i)
        num_list.append(mul)

print(sum(num_list))
    