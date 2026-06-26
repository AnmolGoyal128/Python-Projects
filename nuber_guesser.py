import random

top_of_range = int(input("Type a number: "))
if top_of_range.isdigit():

    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
    random_number = (random.randrange(0, top_of_range))
    print(random_number)