def sum_of_florred_to_tens(a,b):
    # (23 + 47)-->20 + 40 == 60
    # to remove the last digit use // 10
    # to get the last digit use % 10
    a = a // 10 * 10 # 20
    b = b // 10 * 10 # 40
    #return (a + b)

    print(a + b)

def surround_first_two_and_last_two_with_bracket(s):
    a = "["+s[0:2] +"]" + s[2:-2] + "["+ s[-2] + s[-1] +"]"
    print(a)

def number_with_more_unique_digits(n1, n2):
    n1_n_unique = len(set(str(abs(n1))))
    n2_n_unique = len(set(str(abs(n2))))

    if n1_n_unique > n2_n_unique:
        return n1
    elif n2_n_unique> n1_n_unique:
        return n2
    else:
        return(n1, n2)
