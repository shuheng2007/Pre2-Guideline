for i in range(100, 999999):
    if i == sum([int(j) ** len(str(i)) for j in str(i)]):
        print(i)