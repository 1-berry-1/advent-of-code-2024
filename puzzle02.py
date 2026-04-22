path = './input/day02_1.txt'
file = open(path)
file_contents = file.read()

entries = [entry for entry in file_contents.splitlines()]
safe_list = []

for entry in entries:

    entry = [int(i) for i in entry.split()]

    condition1 = (entry == sorted(entry)) or (entry == sorted(entry, reverse=True))

    safe = False
    if condition1:
        safe = True

        for i in range(len(entry)-1):
            if abs(entry[i]-entry[i+1]) < 1 or abs(entry[i]-entry[i+1]) > 3:
                safe = False
                break
            
    

    if safe == False:
        for index, num in enumerate(entry):
            dummy_entry = [i for i in entry]
            dummy_entry.pop(index)

            condition0 = (dummy_entry == sorted(dummy_entry)) or (dummy_entry == sorted(dummy_entry, reverse=True))

            if condition0:
                sub_safe = True

                for i in range(len(dummy_entry)-1):
                    if abs(dummy_entry[i]-dummy_entry[i+1]) < 1 or abs(dummy_entry[i]-dummy_entry[i+1]) >3 :
                        sub_safe = False
                        break
                
                if sub_safe:
                    safe = True
                    break

    safe_list.append(safe)


count = 0
for i in safe_list:
    if i:
        count += 1

print(count)