# Writing to a file
file = open('example.txt', 'w')
file.write('Hello, World!')
file.write('This is a test file.')
file.close()

#Appending to a file
# file = open('example.txt', 'a')
# file.write('\nAppending a new line to the file.')
# file.close()

# Reading from a file
# file = open('example.txt', 'r')
# Reading the entire content of the file
# content = file.read()
# print(content)
# print('-------------------')
# file.close()

#Reading the file line by line
# file = open('example.txt', 'r')
# line = file.readline()
# print(line)
# file.close()

# Reading all lines into a list
# file = open('example.txt', 'r')
# lines = file.readlines()
# print(lines)
# file.close()

# Much Better way to handle files is using the 'with' statement which automatically closes the file after the block of code is executed.
with open('example.txt', 'r') as file:
    print(file.read(10)) # Read first 10 characters
    print(file.read(5)) # Read next 5 characters
    file.seek(18) # Move the cursor back to the beginning of the file
    print(file.read()) # Read the entire content of the file again
    print('-------------------')

# Writting to a file using 'with' statement
with open('output.txt', 'w') as file:
    file.write('Hello, World!\n')
    file.write('This is a new text file.\n')
    file.write('Writing to a file using the with statement.\n')

# Reading from a file using 'with' statement
with open('output.txt', 'r') as file:
    content = file.read()
    print("File content of output.txt:")
    print(content)

# Appending to a file using 'with' statement
with open('output.txt', 'a') as file:
    file.write('Appending a new line to the output file.\n')

# Reading the updated content of the file

with open('output.txt', 'r') as file:
    updated_content = file.read()
    print("Updated content of output.txt:")
    print(updated_content)

# List of line to be written in afile
lines_to_write = [
    "This is the first line.\n",
    "This is the second line.\n",
    "This is the third line.\n"
]

# Writing multiple lines to a file using 'writelines()' method\
with open('lines.txt', 'w') as file:
    file.writelines(lines_to_write)

# Reading the file to verify
with open("lines.txt", 'r') as file:
    print(file.read(6)) # Read first 6 characters
    print(file.read(5)) # Read next 5 characters
    file.seek(22) # Move the cursor back to the beginning of the file
    print(file.read()) # Read the entire content of the file again

f = open('lines.txt', 'r')
for line in f:
    print(line)