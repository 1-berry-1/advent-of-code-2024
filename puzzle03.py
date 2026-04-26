path = './input/day_03.txt'
file = open(path)

file_contents = file.read()
substring = 'mul('
num_list= []

while file_contents.find(substring) != -1:
    pos = file_contents.find(substring)
    final_substring = file_contents[pos+4:]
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
    
    if len(dummy_list) == 2:
        mul = 1
        for i in dummy_list:
            mul *= int(i)
        num_list.append(mul)

print(sum(num_list))
    