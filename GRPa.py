task = int(input())

# if task == "sum_until_0":
#     total = 0
#     n = int(input())
#     while n!= 0: # the terminal condition
#         total+=n # add n to the total
#         n = int(input()) # take the next n form the input

#     print(total)

    #Task 2: total_price
    #total_price: Continuously read pairs of integers from standard input, representing the quantity and price of items, until you receive the string "END". Print the total price of all items.
task == "total_price"
total_price = 0
while True:
    line = input()
    if line == "" or line == "END":
        break
    quantity, price = line.split()
    quantity, price = int(quantity), int(price)
    total_price  += quantity * price
print(total_price)

#Task 3:only_ed_or_ing: Continuously read strings from standard input until you encounter the word "STOP" (case insensitive and not included in the output). Print only those strings that end with "ed" or "ing" (case insensitive).
task == "only_ed_or_ing"
while True:
    line = input()
    if line.lower() == "stop":
        break
    if line.lower().endswith("ed") or line.lower().endswith("ing"):
        print(line)

#Task 4: reverse_sum_palindrome: Continuously read positive integers from standard input until you encounter a "-1"(not included in the output). Print only those integers for which the sum of the number and its reverse is a palindrome.
task == "reverse_sum_palindrome"
n = int(input())
while n!= -1:
    reverseofnum = int(str(n)[::-1])
    sum = n + reverseofnum
    if str(sum) == str(sum)[::-1]:
        print(n)

#task 3:double_string: Continuously read lines from standard input until an empty line is encountered. Print each line repeated twice.
task == "double_string"
while True:
    line= input()
    if line == "":
        break
    print(line*2)

#task 4: odd_char: Continuously read strings from standard input until you encounter a string ending with a "."(include that string with the "." in the output). Extract characters at odd positions (starting from 1) of each line, and print the results in a single line separated by spaces.
task == "odd_char"
while True:
    s= input()
    if s.endswith("."):
        print(s[::2])
        break
    else:
        print(s[::2], end=" ")

#task 5 : only_even_squares: Continuously read numbers from standard input until "NAN" is encountered. Print the square of each number only if it is even.
task == "only_even_squares"
while True:
    s= input()
    if s == "NAN":
        break
    n = int(s)
    if n % 2 == 0:
        print(n ** 2)

# Task 6 :only_odd_lines: Continuously read lines from standard input until "END"(not included in the output) is encountered. Create a string by prepending only the odd lines (starting from 1) with a newline character in between, and print the result which will be the odd lines in

task == "only_odd_lines"
result = ""
line_no = 1
    
while True:
    line = input()
    if line == "END":
        break
            
    if line_no % 2 != 0:
        if result == "":
           result = line
        else:
            result = result + "\n" + line  # Put the NEW line at the end!
                
        line_no += 1
        
    print(result)