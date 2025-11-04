my_dict = {}
while True:
    test = input('for creat enter c for read enter r')
    if test == 'c':
        key = input('Enter key')
        value = input('Enter value')
        if len(my_dict) < 6:
            my_dict[key] = [value, 0]
        else:
            my_dict = {key1:value1 for key1,value1 in my_dict.items() if value1[1] > 1}
            my_dict[key] = [value, 0]
    elif test == 'r':
        key = input('Enter key')
        if key not in my_dict:
            print('not valid')
            print(my_dict)
            continue
        else:
            my_count = my_dict.get(key)[1]
            my_dict[key][1] = my_count + 1
            print(value)
            print(my_dict)
            continue
    else:
        print('input not correct')
        continue