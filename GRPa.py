task = int(input())

if task == "sum_until_0":
    total = 0
    n = int(input())
    while n!= 0: # the terminal condition
        total+=n # add n to the total
        n = int(input()) # take the next n form the input

    print(total)